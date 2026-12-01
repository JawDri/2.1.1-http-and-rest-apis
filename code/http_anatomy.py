"""Lesson 2.1.1: the 4 parts of an HTTP request and the 3 parts of a response, on a free practice API.

  python http_anatomy.py             GET one contact, GET a filtered list, POST a new contact (free)
  python http_anatomy.py --all       also PATCH, DELETE and a wrong ID (the other verbs, and a 404)
  python http_anatomy.py --offline   the same, from the saved responses in samples/ (no internet needed)

The practice API is JSONPlaceholder (https://jsonplaceholder.typicode.com). It answers like a real
CRM's API but saves nothing, so you can't break anything.
Where this comes back: in n8n (Module 3), each step below is one HTTP Request node, filled in with
the same method, URL, headers and body.
"""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

import requests

import course_env  # noqa: F401  (makes every Windows terminal print UTF-8)

BASE = "https://jsonplaceholder.typicode.com"
SAMPLES = Path(__file__).resolve().parent / "samples" / "jsonplaceholder_responses.json"
HEADERS = {"Accept": "application/json", "User-Agent": "http-anatomy-demo"}
SHOW_RESPONSE_HEADERS = ("Content-Type", "Location")
INDENT = " " * 11

# title, method, path (with the query, if any), JSON body
STEPS = [
    ("1. GET: read one contact", "GET", "/users/1", None),
    ("2. GET with a query: filter a list", "GET", "/posts?userId=1", None),
    ("3. POST: create a contact", "POST", "/users", {"name": "Maya Chen", "email": "maya.chen@example.com"}),
]
MORE_STEPS = [
    ("4. PATCH: change one field", "PATCH", "/users/1", {"email": "leanne@example.com"}),
    ("5. DELETE: remove a contact", "DELETE", "/users/1", None),
    ("6. A wrong ID", "GET", "/users/99", None),
]


def block(label, lines):
    """Print a label, then lines lined up under each other."""
    print(f"  {label:<9}{lines[0]}")
    for line in lines[1:]:
        print(INDENT + line)


def shorten(value, limit=40):
    """Cut long strings so a list item fits on screen."""
    if isinstance(value, str) and len(value) > limit:
        return value[:limit] + "..."
    if isinstance(value, dict):
        return {k: shorten(v, limit) for k, v in value.items()}
    return value


def body_lines(body):
    if body is None:
        return ["(none)"]
    if isinstance(body, list):
        first = json.dumps(shorten(body[0]), indent=2).splitlines() if body else []
        return [f"a list of {len(body)} items. The first one:"] + first
    if body == {}:
        return ["{}   (an empty object)"]
    return json.dumps(body, indent=2).splitlines()


def print_request(prepared):
    url = urlsplit(prepared.url)
    print("REQUEST")
    block("Method", [prepared.method])
    block("URL", [prepared.url,
                  f"  base   {url.scheme}://{url.netloc}",
                  f"  path   {url.path}",
                  f"  query  {url.query or '(none)'}"])
    shown = [f"{k}: {v}" for k, v in prepared.headers.items() if k != "Content-Length"]
    block("Headers", shown)
    if prepared.body:
        block("Body", json.dumps(json.loads(prepared.body), indent=2).splitlines())
    else:
        block("Body", [f"(none: a {prepared.method} does not send data)"])


def send_live(prepared):
    r = requests.Session().send(prepared, timeout=20)
    try:
        body = r.json()
    except ValueError:
        body = r.text
    headers = {k: r.headers[k] for k in SHOW_RESPONSE_HEADERS if k in r.headers}
    return r.status_code, r.reason, headers, body


def send_offline(prepared, saved):
    url = urlsplit(prepared.url)
    path = url.path + (f"?{url.query}" if url.query else "")
    answer = saved[f"{prepared.method} {path}"]
    return answer["status"], answer["reason"], answer["headers"], answer["body"]


def what_it_means(method, path, status, body):
    if status == 404:
        return "404 Not Found: there is no contact 99. Wrong ID, not a broken API (Lesson 2.1.2)."
    if method == "GET" and path == "/users/1":
        return f"Read one value: company.name = {body['company']['name']}"
    if method == "GET":
        return f"The query ?userId=1 filtered the list: {len(body)} posts came back."
    if method == "POST":
        return f"{status} Created: the server gave the new contact id {body['id']}. (Practice API: nothing was saved.)"
    if method == "PATCH":
        return f"{status} OK: only the field you sent changed (email = {body['email']})."
    return f"{status} OK: the contact is gone (the practice API only pretends)."


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--all", action="store_true", help="also PATCH, DELETE and a 404")
    parser.add_argument("--offline", action="store_true", help="use the saved responses in samples/")
    args = parser.parse_args()

    saved = None
    if args.offline:
        saved = json.loads(SAMPLES.read_text(encoding="utf-8"))
        print(f"OFFLINE: the responses come from samples/{SAMPLES.name} (saved {saved['_saved_on']}).\n")

    for title, method, path, body in STEPS + (MORE_STEPS if args.all else []):
        prepared = requests.Request(method, BASE + path, headers=HEADERS, json=body).prepare()
        print(f"=== {title} ===")
        print_request(prepared)
        try:
            status, reason, headers, answer = send_offline(prepared, saved) if saved else send_live(prepared)
        except requests.exceptions.RequestException as exc:
            print(f"\nCould not reach {BASE} ({type(exc).__name__}).")
            print("No internet, or the practice API is down. Run it with --offline to see the saved responses.")
            sys.exit(1)
        print("RESPONSE")
        block("Status", [f"{status} {reason}"])
        block("Headers", [f"{k}: {v}" for k, v in headers.items()] or ["(none shown)"])
        block("Body", body_lines(answer))
        print(f"-> {what_it_means(method, path, status, answer)}\n")


if __name__ == "__main__":
    main()
