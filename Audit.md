# AI README Hallucination Audit

| # | False Claim in AI README | What the Code Actually Does | Fix Applied |
|---|---|---|---|
| 1 | Claims scripts accept interactive user input ("user-provided number", "entered integer", "Accepts student details") | None of the 6 scripts use `input()`; all use hardcoded test values | Updated Usage descriptions to reflect hardcoded sample values |
| 2 | Claims `palindrome.py` checks whether a "string or number" is a palindrome | `is_palindrome(text: str)` only checks strings (e.g., `"radar"`) | Removed "or number" from the description |
| 3 | Lists "Adding input validation and exception handling" under Future Improvements | `factorial.py` and `largest.py` already raise `ValueError` for invalid inputs | Noted that validation already exists in those two scripts |
| 4 | Uses wrong directory name `Python-Programs/` in Project Structure and `cd` command | Actual repository name is `python-scripts-audit` | Updated folder name to `python-scripts-audit` |
| 5 | Uses placeholder `<YOUR_REPOSITORY_URL>` in clone command | Real repo URL is `https://github.com/jhalanihimanshu25-byte/python-scripts-audit.git` | Replaced placeholder with the actual GitHub URL |