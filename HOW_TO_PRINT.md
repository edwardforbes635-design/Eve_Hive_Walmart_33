# Printable Questionnaires — Background Server

## Run in background
```bash
python3 serve_questionnaires.py &
```

Then open in any browser:
http://localhost:8765/

Or it will try to auto-open the print page.

## Print
- Open the page
- Ctrl+P / Cmd+P
- Each role is on its own page

## Stop
```bash
pkill -f serve_questionnaires.py
```

Answers stay local. Only high-fitness patterns become hive candidates.
