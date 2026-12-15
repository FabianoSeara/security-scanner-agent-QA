# 🔐 Security Scanner

A command-line security scanner that searches code files for exposed
credentials (passwords, API keys, tokens) accidentally left in the source
code — the same kind of problem that tools like Gitleaks solve in CI/CD
pipelines.

This project grew out of an interest in DevSecOps: the goal was to understand,
hands-on, how this kind of security tool works under the hood — from reading
files to using regular expressions (regex) to detect patterns accurately and
avoid false positives.

## Features

- **Full folder scan**: recursively walks through every `.py` file in a
  directory and its subfolders.
- **Pattern-based detection (regex)**: flags lines where a suspicious word
  (`password`, `token`, `key`, `secret`, `adm`) appears as a variable name
  assigned to a quoted value — not just anywhere in the text, which avoids
  false alarms.
- **Error handling**: shows a friendly message if a file or folder is not
  found, instead of crashing.

## Technologies

- **Python 3** (no external dependencies)
- **re** (regular expressions, standard library)
- **os** (directory navigation, standard library)

## Project structure

```text
security-scanner-agent-QA/
├── scanner.py            # Scanning logic: scan_file and scan_folder
├── main.py               # Command-line interface
├── insecure_example.py   # Sample file with fake credentials for testing
├── test_scanner.py       # Automated tests for the QA Agent
├── qa_agent/             # The QA Agent source code
├── .qa/                  # QA Agent memory (baseline, history)
├── .github/              # CI/CD workflow for GitHub Actions
├── .vscode/              # Local VS Code tasks└── README.md


## How detection works (summary)

The search pattern is:

```python
r"(password|token|key|secret|adm)\s*=\s*[\"'].*[\"']"
```

It matches lines in the format suspicious_word = "value" and ignores
mentions of the word in other contexts (such as lists or comments), which
greatly reduces false positives compared to a plain text search.

## How to run

No dependencies to install — just Python 3.

```bash
git clone https://github.com/FabianoSeara/security-scanner-agent-QA.git
cd security-scanner-agent-QA
python main.py
```

The program will ask for the path of the folder to scan (use . for the
current folder).

## Sample output

```
Enter the folder path: .

Starting scan: .
[ALERT] Suspicious line: api_key = "sk_live_abc123xyz789"
[ALERT] Suspicious line: SECRET_TOKEN = "ghp_1234567890abcdef"

Scan complete.
```

🤖 Automation
This project is fully automated:

Local Watch Mode: Run the VS Code task 
QA Agent: Run Security Scanner Tests to execute the agent quickly during development.

CI/CD Pipeline (GitHub Actions): Every push to the main branch triggers the workflow defined in .github/workflows/qa.yml. This ensures the code is always healthy and the QA Agent's history is continuously updated in the cloud.

## Next steps

- [ ] Support other file extensions (`.js`, `.env`, `.json`)
- [ ] Report scan statistics (files scanned, total alerts)
- [ ] Allow skipping specific folders (such as `__pycache__`, `.git`)

---

Developed by [Fabiano Seára](https://github.com/FabianoSeara) as part of my
career-transition portfolio into technology, with the help of AI (Claude)
during the learning process.
