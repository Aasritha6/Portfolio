# Portfolio

My personal site: one static `index.html`, hosted on Vercel at
[portfolio-coral-two-53.vercel.app](https://portfolio-coral-two-53.vercel.app).

![Projects section](docs/screenshot.png)

## Projects on the site

| Project | Code | Live |
|---|---|---|
| LLM Workflow Engine | [repo](https://github.com/Aasritha6/llm-workflow-engine) | [demo](https://llm-workflow-engine.onrender.com) |
| AI Study Assistant | [repo](https://github.com/Aasritha6/ai-study-assistant) | [demo](https://ai-study-assistant-i1x3.onrender.com) |
| Customer Support Agent | [repo](https://github.com/Aasritha6/customer-support-agent) | [demo](https://customer-support-agent-44ka.onrender.com) |
| S&P 500 Volatility Prediction | [repo](https://github.com/Aasritha6/sp500-volatility-prediction) | [demo](https://sp500-volatility-prediction.onrender.com) |
| Rental Scam Checker | [repo](https://github.com/Aasritha6/rental-scam-checker/tree/fix/resume) | [demo](https://rental-scam-checker.onrender.com) |

The demos run on a free server, so the first load can take a minute.

## Run it

```bash
git clone https://github.com/Aasritha6/Portfolio.git && cd Portfolio
python3 -m http.server 8000
```

Then open http://localhost:8000. There is no build step.

## Tests

```bash
pip install -r requirements-dev.txt
playwright install chromium
python -m pytest -q
```

`tests/test_facts.py` checks the text (links, year, CGPA, removed claims).
`tests/test_layout.py` opens the page in a browser and checks that the menu and the project
cards fit at phone width.

## How it works

The projects are a list called `PROJECTS` in the script at the bottom of `index.html`, and
`renderProjects` turns each entry into a card. The background is drawn on a canvas.
`.vercelignore` lists the files that should not be served with the site.
