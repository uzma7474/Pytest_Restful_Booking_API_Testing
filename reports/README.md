# Reports

This directory contains generated test execution reports.

## HTML Report

Generate an HTML report using:

```bash
pytest -v --html=reports/report.html --self-contained-html



# Allure Report

#Generate Allure results:

pytest -v --alluredir=allure-results

# Generate the report:

allure generate allure-results -o reports/allure-report --clean

#Open the report:

allure open reports/allure-report