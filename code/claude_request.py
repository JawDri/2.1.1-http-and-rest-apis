"""Lesson 2.1.1: one raw HTTP request to Claude, with its parts labelled.

  python claude_request.py --dry-run   show the request, and the same request as a curl command; send nothing
  python claude_request.py             send it (needs your API key; costs a tiny fraction of a cent)

No SDK on purpose: this is exactly what every HTTP tool sends (curl, Hoppscotch, and n8n's HTTP
Request node in Module 3). For your own Python projects, use the official SDK (pip install anthropic),
like Module 1's demos.
"""
import argparse
import json
import os
import sys

import requests

from course_env import load_prices, require_anthropic_key

API_VERSION = "2026-10-21"
MODEL = "claude-haiku-5-5"
PROMPT = "In one short sentence: what is an API?"
HIDDEN = "sk-ant-...(your key, hidden)"
INDENT = " " * 14


def build_request(key):
    base = os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com").rstrip("/")
    headers = {"x-api-key": key, "anthropic-version": API_VERSION, "content-type": "application/json"}
    body = {"model": MODEL, "max_tokens": 1000, "messages": [{"role": "user", "content": PROMPT}]}
    return "POST", base + "/v1/messages", headers, body


def print_request(method, url, headers, body):
    print("THE REQUEST (4 parts)")
    print(f"  1. Method   {method}   <- you send data, so it's a POST")
    print(f"  2. URL      {url}")
    print(f"  3. Headers  x-api-key: {HIDDEN}   <- who you are (Lesson 2.1.2)")
    print(f"{INDENT}anthropic-version: {headers['anthropic-version']}   <- which version of the API's rules")
    print(f"{INDENT}content-type: {headers['content-type']}   <- \"my body is JSON\"")
    print("  4. Body     " + json.dumps(body, indent=2).replace("\n", "\n" + INDENT))


def as_curl(url, headers, body):
    """The same request in the format API docs use (bash). The key stays a variable, never the value."""
    lines = [f"curl {url} \\"]
    for name, value in headers.items():
        value = "$ANTHROPIC_API_KEY" if name == "x-api-key" else value
        lines.append(f'  --header "{name}: {value}" \\')
    lines.append(f"  --data '{json.dumps(body)}'")
    return "\n".join(lines)


def print_response(r):
    print("THE RESPONSE (3 parts)")
    print(f"  1. Status   {r.status_code} {r.reason}")
    print(f"  2. Headers  content-type: {r.headers.get('content-type')}")
    print(f"{INDENT}request-id: {r.headers.get('request-id')}   <- quote it if you ever contact support")
    try:
        data = r.json()
    except ValueError:
        print(f"  3. Body     (not JSON) {r.text[:300]}")
        return 1
    if r.status_code != 200:
        error = data.get("error", {})
        print(f"  3. Body     error type: {error.get('type')}")
        print(f"{INDENT}message: {error.get('message')}")
        print("\nLesson 2.1.2 explains every status code (try its status_code_doctor.py).")
        return 1
    blocks = data["content"]
    names = [b["type"] + (" (empty: hidden by default)" if b["type"] == "thinking" else "") for b in blocks]
    text = next((b["text"] for b in blocks if b["type"] == "text"), None)
    usage = data["usage"]
    haiku = load_prices()["models"]["haiku"]
    cost = (usage["input_tokens"] * haiku["input"] + usage["output_tokens"] * haiku["output"]) / 1e6
    print(f"  3. Body     content blocks: {', '.join(names)}")
    print(f"{INDENT}the text block: {json.dumps(text) if text else '(none: see stop_reason)'}")
    print(f"{INDENT}usage: {usage['input_tokens']} tokens in, {usage['output_tokens']} out "
          f"(thinking included) = ${cost:.6f}")
    print(f"{INDENT}stop_reason: {data['stop_reason']}")
    print("\nThe answer is the block whose type is \"text\". Don't assume it's the first one (Lesson 2.2.1).")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="print the request, send nothing")
    args = parser.parse_args()

    if args.dry_run:
        method, url, headers, body = build_request(HIDDEN)
        print_request(method, url, headers, body)
        print("\nThe same request as a curl command (the format API docs use):\n")
        print(as_curl(url, headers, body))
        print("\nIn n8n (Module 3): HTTP Request node > Import cURL > paste it.")
        print("--dry-run: nothing was sent.")
        return 0

    method, url, headers, body = build_request(require_anthropic_key())
    print_request(method, url, headers, body)
    print("\nSending it to Claude Haiku 5.5...\n")
    try:
        r = requests.request(method, url, headers=headers, json=body, timeout=60)
    except requests.exceptions.RequestException as exc:
        print(f"Could not reach the API ({type(exc).__name__}). Check your internet connection.")
        return 1
    return print_response(r)


if __name__ == "__main__":
    sys.exit(main())
