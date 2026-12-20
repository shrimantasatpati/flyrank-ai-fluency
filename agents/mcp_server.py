"""Standards-compliant MCP stdio JSON-RPC 2.0 server uniting all 3 personal agents.

Exposes:
  - Tools (12):
      Study Coach:  study_list_papers, study_add_paper, study_due_cards,
                    study_review_card, study_build_quiz
      Task Triage:  triage_classify_task, triage_add_task, triage_action_plan
      Job Tracker:  jobs_list_applications, jobs_due_followups,
                    jobs_audit_jd_fit, jobs_draft_followup
  - Resources (3):
      ai-fluency://study/summary
      ai-fluency://triage/plan
      ai-fluency://jobs/pipeline
  - Prompts (3):
      study-quiz-session, weekly-triage-review, jd-fit-audit

Transport: newline-delimited UTF-8 JSON-RPC 2.0 over stdin/stdout (MCP stdio spec).
Pure Python 3.11 stdlib. Never print logs to stdout (stderr only).
"""

from __future__ import annotations

import json
import sys
from typing import Any, Callable, Dict, List, Optional

from . import job_tracker, study_coach, task_triage

SERVER_INFO = {"name": "flyrank-ai-fluency-agents", "version": "1.0.0"}
SUPPORTED_PROTOCOL_VERSION = "2024-11-05"

TOOLS: List[Dict[str, Any]] = [
    {
        "name": "study_list_papers",
        "description": "List saved ML/AI papers in the local study library, optionally filtered by tag.",
        "inputSchema": {
            "type": "object",
            "properties": {"tag": {"type": "string", "description": "Optional lowercase tag filter (e.g., ml, mcp)"}},
        },
    },
    {
        "name": "study_add_paper",
        "description": "Save a paper note and key takeaway into the local study library.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "topic": {"type": "string"},
                "key_takeaway": {"type": "string"},
                "source_url": {"type": "string"},
                "tags": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["title", "topic", "key_takeaway"],
        },
    },
    {
        "name": "study_due_cards",
        "description": "List SM-2 spaced-repetition flashcards due for review on or before a date.",
        "inputSchema": {
            "type": "object",
            "properties": {"as_of": {"type": "string", "description": "ISO date YYYY-MM-DD (defaults to today)"}},
        },
    },
    {
        "name": "study_review_card",
        "description": "Record an SM-2 flashcard review score (integer 0-5) and compute next due date.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "card_id": {"type": "string"},
                "quality": {"type": "integer", "minimum": 0, "maximum": 5},
            },
            "required": ["card_id", "quality"],
        },
    },
    {
        "name": "study_build_quiz",
        "description": "Build a grounded recall quiz strictly from saved papers/flashcards (refuses to hallucinate unknown topics).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string"},
                "limit": {"type": "integer", "minimum": 1, "maximum": 10},
            },
        },
    },
    {
        "name": "triage_classify_task",
        "description": "Classify a task into Just Me / Delegate / Collaborate / Automate with Effort×Impact score and human-gate lock.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "minutes": {"type": "integer", "minimum": 1},
                "impact": {"type": "integer", "minimum": 1, "maximum": 5},
                "effort": {"type": "integer", "minimum": 1, "maximum": 5},
            },
            "required": ["title"],
        },
    },
    {
        "name": "triage_add_task",
        "description": "Classify and persist a task into the local triage backlog.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "minutes": {"type": "integer", "minimum": 1},
                "impact": {"type": "integer", "minimum": 1, "maximum": 5},
                "effort": {"type": "integer", "minimum": 1, "maximum": 5},
            },
            "required": ["title"],
        },
    },
    {
        "name": "triage_action_plan",
        "description": "Return the prioritized daily triage action plan and estimated time saved.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "jobs_list_applications",
        "description": "List tracked job/internship applications, optionally filtered by status.",
        "inputSchema": {
            "type": "object",
            "properties": {"status": {"type": "string"}},
        },
    },
    {
        "name": "jobs_due_followups",
        "description": "Find active job/internship applications with follow-ups due on or before a date.",
        "inputSchema": {
            "type": "object",
            "properties": {"as_of": {"type": "string", "description": "ISO date YYYY-MM-DD"}},
        },
    },
    {
        "name": "jobs_audit_jd_fit",
        "description": "Audit a job description against strictly verified public skills (flags unverified gap terms honestly).",
        "inputSchema": {
            "type": "object",
            "properties": {"jd_text": {"type": "string"}},
            "required": ["jd_text"],
        },
    },
    {
        "name": "jobs_draft_followup",
        "description": "Draft a concise follow-up email for human review (never sends automatically).",
        "inputSchema": {
            "type": "object",
            "properties": {"app_id": {"type": "string"}},
            "required": ["app_id"],
        },
    },
]

RESOURCES: List[Dict[str, Any]] = [
    {
        "uri": "ai-fluency://study/summary",
        "name": "Study Library Summary",
        "description": "Counts of saved papers, flashcards, due cards, and logged reviews.",
        "mimeType": "application/json",
    },
    {
        "uri": "ai-fluency://triage/plan",
        "name": "Daily Triage Action Plan",
        "description": "Current prioritized task backlog with human-gate markers.",
        "mimeType": "application/json",
    },
    {
        "uri": "ai-fluency://jobs/pipeline",
        "name": "Job & Internship Pipeline",
        "description": "Tracked applications stored locally (auto-submission disabled).",
        "mimeType": "application/json",
    },
]

PROMPTS: List[Dict[str, Any]] = [
    {
        "name": "study-quiz-session",
        "description": "Start a grounded recall quiz strictly from saved papers/flashcards.",
        "arguments": [{"name": "topic", "description": "Topic filter (e.g., mcp, evaluation)", "required": False}],
    },
    {
        "name": "weekly-triage-review",
        "description": "Review open tasks, confirm human gates, and pick top 3 priorities.",
        "arguments": [],
    },
    {
        "name": "jd-fit-audit",
        "description": "Audit a job description honestly without claiming unverified skills.",
        "arguments": [{"name": "jd_text", "description": "Raw job description text", "required": True}],
    },
]


def _dispatch_tool(name: str, args: Dict[str, Any]) -> Any:
    handlers: Dict[str, Callable[[Dict[str, Any]], Any]] = {
        "study_list_papers": lambda a: study_coach.list_papers(tag=a.get("tag")),
        "study_add_paper": lambda a: study_coach.add_paper(
            title=a["title"],
            topic=a["topic"],
            key_takeaway=a["key_takeaway"],
            source_url=a.get("source_url", ""),
            tags=a.get("tags"),
        ),
        "study_due_cards": lambda a: study_coach.get_due_flashcards(as_of=a.get("as_of")),
        "study_review_card": lambda a: study_coach.review_flashcard(card_id=a["card_id"], quality=a["quality"]),
        "study_build_quiz": lambda a: study_coach.build_quiz(topic=a.get("topic"), limit=a.get("limit", 3)),
        "triage_classify_task": lambda a: task_triage.classify_task(
            title=a["title"],
            minutes=a.get("minutes", 30),
            impact=a.get("impact", 3),
            effort=a.get("effort", 2),
        ),
        "triage_add_task": lambda a: task_triage.add_task(
            title=a["title"],
            minutes=a.get("minutes", 30),
            impact=a.get("impact", 3),
            effort=a.get("effort", 2),
        ),
        "triage_action_plan": lambda _: task_triage.build_action_plan(),
        "jobs_list_applications": lambda a: job_tracker.list_applications(status=a.get("status")),
        "jobs_due_followups": lambda a: job_tracker.get_due_followups(as_of=a.get("as_of")),
        "jobs_audit_jd_fit": lambda a: job_tracker.audit_jd_fit(jd_text=a["jd_text"]),
        "jobs_draft_followup": lambda a: job_tracker.draft_followup_note(app_id=a["app_id"]),
    }
    if name not in handlers:
        raise ValueError(f"Unknown tool: {name}")
    return handlers[name](args)


def handle_request(req: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Process one JSON-RPC 2.0 request and return a response dict (or None for notifications)."""
    method = req.get("method", "")
    req_id = req.get("id")
    params = req.get("params") or {}

    if method.startswith("notifications/"):
        return None

    try:
        if method == "initialize":
            client_proto = params.get("protocolVersion") or SUPPORTED_PROTOCOL_VERSION
            result = {
                "protocolVersion": client_proto,
                "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
                "serverInfo": SERVER_INFO,
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            tool_name = params.get("name", "")
            tool_args = params.get("arguments") or {}
            try:
                payload = _dispatch_tool(tool_name, tool_args)
                result = {
                    "content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
                    "isError": False,
                }
            except Exception as exc:
                result = {
                    "content": [{"type": "text", "text": f"Tool error: {exc}"}],
                    "isError": True,
                }
        elif method == "resources/list":
            result = {"resources": RESOURCES}
        elif method == "resources/read":
            uri = params.get("uri", "")
            if uri == "ai-fluency://study/summary":
                data = study_coach.get_summary()
            elif uri == "ai-fluency://triage/plan":
                data = task_triage.build_action_plan()
            elif uri == "ai-fluency://jobs/pipeline":
                data = {"applications": job_tracker.list_applications()}
            else:
                return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32002, "message": f"Resource not found: {uri}"}}
            result = {
                "contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, indent=2)}]
            }
        elif method == "prompts/list":
            result = {"prompts": PROMPTS}
        elif method == "prompts/get":
            p_name = params.get("name", "")
            p_args = params.get("arguments") or {}
            if p_name == "study-quiz-session":
                topic = p_args.get("topic", "all saved topics")
                msg = f"Call study_build_quiz(topic='{topic}') and quiz me one question at a time without revealing the reference answer early."
            elif p_name == "weekly-triage-review":
                msg = "Call triage_action_plan(), verify every [HUMAN GATE] task stays locked to Just Me, and recommend my top 3 actions."
            elif p_name == "jd-fit-audit":
                jd = p_args.get("jd_text", "[PASTE JD]")
                msg = f"Call jobs_audit_jd_fit on the text below and report matched verified skills plus honest gap terms:\n\n{jd}"
            else:
                return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Unknown prompt: {p_name}"}}
            result = {
                "description": f"Prompt template: {p_name}",
                "messages": [{"role": "user", "content": {"type": "text", "text": msg}}],
            }
        else:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}

        if req_id is None:
            return None
        return {"jsonrpc": "2.0", "id": req_id, "result": result}
    except Exception as exc:
        if req_id is None:
            return None
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32603, "message": str(exc)}}


def serve_stdio() -> None:
    """Run newline-delimited JSON-RPC 2.0 loop over stdin/stdout."""
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}}
            sys.stdout.write(json.dumps(err) + "\n")
            sys.stdout.flush()
            continue
        resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    serve_stdio()
