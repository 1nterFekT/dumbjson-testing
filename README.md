# Setup

```
python -m venv .venv
.\.venv\Scrips\activate
pip install -r requirements.txt
```

# Run tests

```
pytest
pytest -m positive
pytest -m negative
pytest --cov=tests --cov-report=term-missing
```

# Allure setup

To create an Allure report you need to install **Java** (>=8) and **Allure CLI**.
Install **Allure CLI** with scoop `scoop install allure` or npm `npm install -g allure-commandline --save-dev`.

After everything prepared use commands below.

```
pytest --clean-alluredir
allure serve allure-results
```
