# ML

My machine learning learning log. One folder per project, one shared uv environment.

## Projects

| Folder | What | Status |
|---|---|---|
| [`churn/`](churn/) | Telco customer churn: EDA, then models | EDA done |

## Setup

```bash
uv sync
uv run main.py        # downloads the churn data on first run
uv run jupyter lab    # or open the notebooks in VS Code
```

Data files are not committed. They're downloaded by the scripts.