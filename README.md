# QA Automation Link Checker

A simple QA automation script using Playwright (Python) to:

- Measure page load time
- Extract all links from a webpage
- Validate links (working/broken)
- Handle relative & absolute URLs

## Tech Stack
- Python
- Playwright

## Sample Output

  - Page title: GitHub
  - Load time: 1.19 seconds
  - Total links found: 154

Checking: /login → OK
Checking: #start-of-content → Skipped

## How to Run

```bash
pip install playwright
playwright install
python test_site.py
