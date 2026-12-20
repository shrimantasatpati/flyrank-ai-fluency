"""Unit & integration tests covering FL-04 workflow, all 3 agents, MCP stdio RPC, and site QA."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

from agents import eval_harness, job_tracker, mcp_server, study_coach, task_triage
from workflows import weekly_digest

ROOT = Path(__file__).resolve().parent.parent


class TestWeeklyDigestWorkflow(unittest.TestCase):
    def test_all_five_samples_pass_qa(self) -> None:
        samples = sorted((ROOT / "workflows" / "sample_inputs").glob("*.md"))
        self.assertEqual(len(samples), 5)
        for s in samples:
            res = weekly_digest.run_pipeline(s, out_dir=None)
            self.assertTrue(res["qa_passed"], f"QA failed for {s.name}")
            self.assertGreaterEqual(res["item_count"], 5)

    def test_high_stakes_locked_to_just_me(self) -> None:
        items = weekly_digest.classify_items([
            "Send salary negotiation email [15m] [URGENT]",
            "Audit sitemap links [20m]",
        ])
        by_title = {i.title: i for i in items}
        self.assertEqual(by_title["Send salary negotiation email"].mode, "Just Me")
        self.assertTrue(by_title["Send salary negotiation email"].human_gate)
        self.assertEqual(by_title["Audit sitemap links"].mode, "Automate")


class TestThreeAgentSuite(unittest.TestCase):
    def test_eval_harness_all_18_pass(self) -> None:
        rep = eval_harness.run_all_evals(write_report=False)
        self.assertEqual(rep["total_cases"], 18)
        self.assertEqual(rep["failed"], 0, f"Failed evals: {[c for c in rep['cases'] if not c['passed']]}")

    def test_isolated_crud_flows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            p = study_coach.add_paper("Unit Paper", "ml", "Notes.", tags=["ml"], base_dir=d)
            self.assertTrue(p["id"].startswith("P"))
            c = study_coach.add_flashcard("Q?", "A.", topic="ml", base_dir=d)
            rev = study_coach.review_flashcard(c["id"], 4, today=date(2026, 12, 21), base_dir=d)
            self.assertEqual(rev["interval_days"], 1)

            t = task_triage.add_task("Format changelog table", minutes=10, impact=2, effort=1, base_dir=d)
            done = task_triage.complete_task(t["id"], base_dir=d)
            self.assertEqual(done["status"], "done")

            j = job_tracker.add_application("Test Co", "AI Eng", status="applied", base_dir=d)
            upd = job_tracker.update_status(j["id"], "interview", notes="Intro booked", base_dir=d)
            self.assertEqual(upd["status"], "interview")


class TestMCPStdioServer(unittest.TestCase):
    def test_stdio_jsonrpc_roundtrip(self) -> None:
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "clientInfo": {"name": "test"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "resources/list"},
            {"jsonrpc": "2.0", "id": 4, "method": "prompts/list"},
            {
                "jsonrpc": "2.0",
                "id": 5,
                "method": "tools/call",
                "params": {"name": "triage_classify_task", "arguments": {"title": "Send recruiter email"}},
            },
            {
                "jsonrpc": "2.0",
                "id": 6,
                "method": "tools/call",
                "params": {"name": "jobs_audit_jd_fit", "arguments": {"jd_text": "Python, MCP, and Kubernetes"}},
            },
            {"jsonrpc": "2.0", "id": 7, "method": "resources/read", "params": {"uri": "ai-fluency://study/summary"}},
        ]
        stdin_payload = "\n".join(json.dumps(r) for r in requests) + "\n"
        proc = subprocess.run(
            [sys.executable, "-m", "agents.mcp_server"],
            input=stdin_payload,
            capture_output=True,
            text=True,
            cwd=str(ROOT),
            timeout=15,
            check=True,
        )
        lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 7)  # notification emits no response
        resps = {json.loads(ln)["id"]: json.loads(ln) for ln in lines}

        self.assertEqual(resps[1]["result"]["serverInfo"]["name"], mcp_server.SERVER_INFO["name"])
        self.assertEqual(len(resps[2]["result"]["tools"]), 12)
        self.assertEqual(len(resps[3]["result"]["resources"]), 3)
        self.assertEqual(len(resps[4]["result"]["prompts"]), 3)

        triage_payload = json.loads(resps[5]["result"]["content"][0]["text"])
        self.assertEqual(triage_payload["mode"], "Just Me")

        jd_payload = json.loads(resps[6]["result"]["content"][0]["text"])
        self.assertIn("python", jd_payload["matched_verified_skills"])
        self.assertIn("kubernetes", jd_payload["unverified_or_gap_terms"])

        study_sum = json.loads(resps[7]["result"]["contents"][0]["text"])
        self.assertIn("papers_saved", study_sum)


if __name__ == "__main__":
    unittest.main()
