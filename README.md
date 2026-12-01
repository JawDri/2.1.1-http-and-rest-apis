# Lesson 2.1.1 — HTTP & REST APIs From Scratch

Demo code for **Lesson 2.1.1** of *AI Automation: From Scratch* (Module 2).

<!-- links:start -->
<!-- links:end -->

<!-- files:start -->
| File | What it shows | Needs |
|---|---|---|
| [`http_anatomy.py`](code/http_anatomy.py) | The 4 parts of a request (method, URL, headers, body) and the 3 parts of a response (status, headers, body), on a free practice API: GET one contact, GET a filtered list, POST a new contact. `--all` adds PATCH, DELETE and a wrong ID (404). `--offline` uses the saved answers in `samples/`. | internet (free), or nothing with `--offline` |
| [`claude_request.py`](code/claude_request.py) | One raw HTTP request to Claude with every part labelled, then the same request as a curl command. `--dry-run` sends nothing. | API key, a tiny fraction of a cent (Claude Haiku 5.5) |
<!-- files:end -->

## Get the code
- **Download:** the green **Code** button → **Download ZIP**, then unzip it.
- **Or clone:** `git clone https://github.com/JawDri/2.1.1-http-and-rest-apis.git`

Keep the folder's name as it is: `setup.ps1` and `run.ps1` read the lesson number (2.1.1) from it.

## Run it
Everything is in [`code/README.md`](code/README.md): set up once (`setup.ps1` on Windows, a virtual environment on
Mac / Linux), then run the demos from the `code` folder.

## Your API key stays on your computer
The scripts that call the API read your key from your own key file, outside this folder:
`%USERPROFILE%\.ai-automation-from-scratch\.env` on Windows, `~/.ai-automation-from-scratch/.env` on Mac / Linux.
`code/.env.example` is only the template: never put a real key in it. `.gitignore` keeps `.env` files out of git,
so a fork or a pull request can't carry a key by mistake.
