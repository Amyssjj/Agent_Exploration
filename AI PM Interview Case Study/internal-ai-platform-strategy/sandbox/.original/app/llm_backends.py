"""Model backends shared by every case. Copy into sandbox/app/ (scaffold.py does this).

    call_model(system, user, schema=None, max_tokens=2000) -> str | None

Order in auto mode (PREFIX + "BACKEND" = auto, the default): Claude Code headless, then Antigravity, then the
Claude API. A backend that fails (not installed, not signed in, timed out) is skipped for the rest of the run.
If none answers, call_model returns None and the caller must fall back to code.

Env vars (PREFIX is set per case by scaffold.py, e.g. "ARRIVEBY_"):
  BACKEND        auto | claude | agy | api
  CLAUDE_MODEL   default claude-opus-5-5     CLAUDE_EFFORT  default medium
  AGY_MODEL      default gemini-4-neon-high  (`agy models` lists ids; effort is part of the id)
  MODEL          default claude-opus-5-5     EFFORT         default low   (Claude API)
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import threading
import time

PREFIX = "PLATFORM_"


def _env(name: str, default: str) -> str:
    return os.environ.get(PREFIX + name, default)


BACKEND = _env("BACKEND", "auto")
CLAUDE_MODEL = _env("CLAUDE_MODEL", "claude-opus-5-5")
CLAUDE_EFFORT = _env("CLAUDE_EFFORT", "medium")
AGY_MODEL = _env("AGY_MODEL", "gemini-4-neon-high")
MODEL = _env("MODEL", "claude-opus-5-5")
EFFORT = _env("EFFORT", "low")
ORDER = {"auto": ["claude", "agy", "api"]}.get(BACKEND, [BACKEND])

PRICES = {"claude-opus-5-5": (4.00, 20.00), "claude-sonnet-5-5": (2.00, 10.00), "claude-haiku-5-5": (0.10, 0.50)}
USAGE = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0, "latency_s": 0.0,
         "fallbacks_to_code": 0, "served_by": set()}
_lock = threading.Lock()
_disabled: dict[str, str] = {}
_client = None
_client_error = None


def _get_client():
    global _client, _client_error
    if _client is not None or _client_error is not None:
        return _client
    try:
        import anthropic
        _client = anthropic.Anthropic()
    except Exception as e:
        _client_error = f"{type(e).__name__}: {e}"
    return _client


def _installed(b: str) -> bool:
    return {"claude": lambda: shutil.which("claude") is not None, "agy": lambda: shutil.which("agy") is not None,
            "api": lambda: _get_client() is not None}.get(b, lambda: False)()


def candidates() -> list[str]:
    return [b for b in ORDER if b not in _disabled and _installed(b)]


def available() -> bool:
    return bool(candidates())


def _label(b: str) -> str:
    return {"claude": f"claude-code:{CLAUDE_MODEL}/{CLAUDE_EFFORT}", "agy": f"agy:{AGY_MODEL}", "api": f"api:{MODEL}"}[b]


def model_name() -> str | None:
    if USAGE["served_by"]:
        return ", ".join(sorted(USAGE["served_by"]))
    c = candidates()
    return _label(c[0]) if c else None


def skipped() -> dict:
    return dict(_disabled)


def cost_label() -> str:
    m = model_name() or ""
    return f"${USAGE['cost_usd']:.4f}" if m.startswith("api:") else ("subscription quota" if m else "$0")


def _last_json(stdout: str):
    for line in reversed((stdout or "").strip().splitlines()):
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            continue
    return None


def _prompt(system: str, user: str) -> str:
    return f"{system}\n\n---\nInput:\n{user}\n---\nAnswer directly. Call no tools."


def _call_claude(system, user, schema):
    # Isolated: no user settings or hooks (--setting-sources project, in an empty folder), no skills or slash
    # commands, and our own system prompt instead of Claude Code's default, so the user's CLAUDE.md, hooks and
    # memories can't leak into the product's output.
    cmd = ["claude", "-p", "--model", CLAUDE_MODEL, "--effort", CLAUDE_EFFORT, "--output-format", "json",
           "--setting-sources", "project", "--disable-slash-commands",
           "--system-prompt", system + "\nAnswer directly. Call no tools."]
    if schema:
        cmd += ["--json-schema", json.dumps(schema)]
    t0 = time.time()
    with tempfile.TemporaryDirectory() as d:
        try:
            r = subprocess.run(cmd, cwd=d, input=user, capture_output=True, text=True, timeout=240)
        except subprocess.TimeoutExpired:
            return None, "timed out"
    out = _last_json(r.stdout)
    if out is None:
        return None, (r.stderr or r.stdout or "no output").strip()[:200]
    if out.get("is_error"):
        return None, str(out.get("result", "error"))[:200]
    u = out.get("usage") or {}
    with _lock:
        USAGE["latency_s"] += time.time() - t0
        USAGE["calls"] += 1
        USAGE["input_tokens"] += sum(u.get(k, 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        USAGE["output_tokens"] += u.get("output_tokens", 0)
        USAGE["cost_usd"] += float(out.get("total_cost_usd") or 0)
    if schema:
        so = out.get("structured_output")
        if so is None:
            try:
                so = json.loads(out.get("result", ""))
            except (json.JSONDecodeError, TypeError):
                return None, "no structured output"
        return json.dumps(so), None
    return out.get("result"), None


def _call_agy(system, user, schema):
    cmd = ["agy", "--model", AGY_MODEL, "--output-format", "json"]
    if schema:
        cmd += ["--json-schema", json.dumps(schema)]
    cmd.append(f"-p={_prompt(system, user)}")
    t0 = time.time()
    with tempfile.TemporaryDirectory() as d:
        try:
            r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=240, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return None, "timed out"
    out = _last_json(r.stdout)
    if out is None:
        return None, (r.stderr or "no output").strip()[:200]
    if out.get("status") != "SUCCESS":
        return None, str(out.get("error", "error"))[:200]
    u = out.get("usage", {})
    with _lock:
        USAGE["latency_s"] += time.time() - t0
        USAGE["calls"] += 1
        USAGE["input_tokens"] += u.get("input_tokens", 0)
        USAGE["output_tokens"] += u.get("output_tokens", 0)
    if schema:
        so = out.get("structured_output")
        return (json.dumps(so), None) if so is not None else (None, "no structured output")
    return out.get("response"), None


def _call_api(system, user, schema, max_tokens):
    client = _get_client()
    if client is None:
        return None
    import anthropic
    kwargs = dict(model=MODEL, max_tokens=max_tokens, system=system, messages=[{"role": "user", "content": user}],
                  output_config={"effort": EFFORT, **({"format": {"type": "json_schema", "schema": schema}} if schema else {})})
    if MODEL in ("claude-opus-5-5", "claude-sonnet-5-5"):
        kwargs.update(betas=["server-side-fallback-2026-07-01"], fallbacks="default")
        create = client.beta.messages.create
    else:
        create = client.messages.create
    t0 = time.time()
    try:
        resp = create(**kwargs)
    except (anthropic.RateLimitError, anthropic.APIStatusError, anthropic.APIConnectionError) as e:
        print(f"[llm] API error: {e}")
        return None
    u = resp.usage
    pin, pout = PRICES.get(MODEL, (4.0, 20.0))
    with _lock:
        USAGE["latency_s"] += time.time() - t0
        USAGE["calls"] += 1
        USAGE["input_tokens"] += u.input_tokens
        USAGE["output_tokens"] += u.output_tokens
        USAGE["cost_usd"] += (u.input_tokens * pin + u.output_tokens * pout) / 1e6
    if resp.stop_reason == "refusal":
        return None
    return next((b.text for b in resp.content if b.type == "text"), None)


def call_model(system: str, user: str, schema: dict | None = None, max_tokens: int = 2000) -> str | None:
    for b in candidates():
        if b == "api":
            text = _call_api(system, user, schema, max_tokens)
            if text is not None:
                with _lock:
                    USAGE["served_by"].add(_label(b))
                return text
            continue
        text, err = (_call_claude if b == "claude" else _call_agy)(system, user, schema)
        if text is not None:
            with _lock:
                USAGE["served_by"].add(_label(b))
            return text
        with _lock:
            if b not in _disabled:
                _disabled[b] = err or "failed"
                print(f"[llm] {_label(b)} unavailable ({(err or 'failed')[:120]}); trying the next backend")
    with _lock:
        USAGE["fallbacks_to_code"] += 1
    return None
