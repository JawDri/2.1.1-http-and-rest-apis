# Lesson 2.1.1 — demo code: HTTP & REST APIs From Scratch

| File | What it shows | Needs |
|---|---|---|
| `http_anatomy.py` | The 4 parts of a request (method, URL, headers, body) and the 3 parts of a response (status, headers, body), on a free practice API: GET one contact, GET a filtered list, POST a new contact. `--all` adds PATCH, DELETE and a wrong ID (404). `--offline` uses the saved answers in `samples/`. | internet (free), or nothing with `--offline` |
| `claude_request.py` | One raw HTTP request to Claude with every part labelled, then the same request as a curl command. `--dry-run` sends nothing. | API key, a tiny fraction of a cent (Claude Haiku 5.5) |

`samples/jsonplaceholder_responses.json` = the practice API's answers, saved for `--offline`.
The practice API is [JSONPlaceholder](https://jsonplaceholder.typicode.com): it answers like a real
API but saves nothing.

## Try it without code first: Hoppscotch
[hoppscotch.io](https://hoppscotch.io) is a free, open-source API client that runs in your browser
(no install, no account needed).
1. Method **GET**, URL `https://jsonplaceholder.typicode.com/users/1`, click **Send**.
   You get `200 OK` and a JSON body: find `company` → `name`.
2. Method **POST**, URL `https://jsonplaceholder.typicode.com/users`. Under **Body**, pick
   `application/json` and paste `{"name": "Maya Chen", "email": "maya.chen@example.com"}`. Send: `201 Created`.

Never paste a real API key into a tool or website you don't trust. To call Claude, use
`claude_request.py` (your key stays in your key file).

## Set up on Windows (once per computer)
PowerShell and Python 3.10 or newer ([python.org](https://www.python.org/downloads/), tick
"Add python.exe to PATH"). Open PowerShell **in this folder** (in Explorer: Shift + right-click →
"Open PowerShell window here", or `cd` to it) and run:
```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```
It creates this lesson's Python environment from `requirements.txt` in
`%LOCALAPPDATA%\ai-automation-from-scratch\venvs\M2_2.1.1` (outside this folder, so the folder stays
small and Windows' path-length limit is never hit). Run it again any time: it repairs a broken setup.

## Run on Windows
```powershell
.\run.ps1 http_anatomy.py
.\run.ps1 http_anatomy.py --all
.\run.ps1 http_anatomy.py --offline
.\run.ps1 claude_request.py --dry-run
.\run.ps1 claude_request.py
```
If PowerShell refuses to run `.\run.ps1`:

- "running scripts is disabled": allow local scripts once for your user with
  `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or run
  `powershell -ExecutionPolicy Bypass -File .\run.ps1 <script.py>` instead.
- "not digitally signed": Windows marked these files as downloaded (from a zip, for example).
  Unblock them once, from this folder: `Get-ChildItem -Recurse | Unblock-File`.

The curl command that `claude_request.py --dry-run` prints is in the format API docs use (bash). In
Windows PowerShell, `curl` is a different command: paste the curl into a tool instead (n8n's HTTP
Request node can import it, Module 3), or run it in Git Bash or WSL.

## Mac / Linux
`setup.ps1` and `run.ps1` are for Windows. With Python 3.10 or newer (check: `python3 --version`), open
a terminal in this folder and set up once:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
Then run the demos (same options as on Windows):
```bash
python http_anatomy.py
python http_anatomy.py --all
python http_anatomy.py --offline
python claude_request.py --dry-run
python claude_request.py
```
In a new terminal, run `source .venv/bin/activate` first. On Ubuntu/Debian, if `python3 -m venv` fails:
`sudo apt install python3-venv`.

## API key (only for the scripts marked "API key")
1. Create a key at [platform.claude.com](https://platform.claude.com) (add ~$5 credit and a monthly
   spend limit first: Lesson 1.2.1).
2. Paste it after `ANTHROPIC_API_KEY=` in your key file, which lives **outside this folder** (one file
   for every lesson):
   - Windows: `setup.ps1` already created it. Open it with
     `notepad $env:USERPROFILE\.ai-automation-from-scratch\.env`, paste your key and save.
   - Mac / Linux: create it once (`-n` keeps the file if you already made it), then paste your key:
     ```bash
     mkdir -p ~/.ai-automation-from-scratch
     cp -n .env.example ~/.ai-automation-from-scratch/.env
     nano ~/.ai-automation-from-scratch/.env   # save: Ctrl+O, Enter. Quit: Ctrl+X
     ```
3. `.env.example` in this folder is only the template. Never put a real key in it: anyone you share
   this folder with would see it.
4. Every script that calls the API has `--dry-run`: it prints the exact request and sends nothing.

## Helper files (the demos need them; no need to edit them)
- `course_env.py`: the shared helper every demo imports (finds your API key, loads prices, prints UTF-8).
- `setup.ps1` and `run.ps1`: set up this lesson once, then run a demo (Windows).
- `.env.example`: the template for your key file.
- `prices.json`: Claude's prices per 1M tokens, used to show what a call cost.
