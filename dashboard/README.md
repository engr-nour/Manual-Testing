# Test Execution & Defect Dashboard

`test-results-dashboard.png` shows the test results in four simple charts: passed and failed, results by area, defects by severity, and defects by stage and severity.

The charts are built from `test-cases/test-cases.csv` and `defects/defects.csv`. To rebuild the image after the data changes, run `python generate_dashboard.py` in this folder (it needs Python and the matplotlib package).
