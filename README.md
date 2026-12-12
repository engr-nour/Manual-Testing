# Manual Testing Portfolio: SauceDemo & DummyJSON

By Ahmed Nour

Manual testing of the SauceDemo web shop (https://www.saucedemo.com) and the DummyJSON API (https://dummyjson.com), two public practice sites built with intentional defects. This repository holds the complete project: the test plan, the test summary report, the regression checklist, the 72 test cases, the defect list with a detailed report for each defect, the evidence (screenshots and recordings), and the Postman collection.

Testing period: October to December 2026

## Project Overview

This project covers two stages of testing:

| Stage | Application | Test cases | Results | Defects |
|---|---|---|---|---|
| 1. Web Application Testing | SauceDemo (https://www.saucedemo.com) | 62 (TC-001 to TC-062) | 35 passed, 27 failed | 20 (7 High, 9 Medium, 4 Low) |
| 2. API Testing | DummyJSON (https://dummyjson.com) | 10 (TC-063 to TC-072) | 7 passed, 3 failed | 3 (Low) |

**Stage 1: Web Application Testing (SauceDemo).** Tested in Chrome, Firefox, and Edge:

- Login, products and sorting, cart, checkout form, and the full purchase flow
- The four special test users (problem_user, error_user, visual_user, performance_glitch_user), compared with the standard user
- Cross-browser checks, a phone-size window, and zoom levels
- Keyboard navigation, message clarity, and text readability

**Stage 2: API Testing (DummyJSON).** Tested manually with Postman:

- GET, POST, PUT, and DELETE requests, with valid and invalid input
- Status codes, response content, response headers, and response time

Together, the two stages give 72 test cases and 23 defects.

## Results at a glance

| Metric | Result |
|---|---|
| Test cases written and run | 72 |
| Passed | 42 |
| Failed | 30 |
| Defects reported | 23 (7 High, 9 Medium, 7 Low) |
| Browsers | Chrome 154.0.8037.97, Firefox 157.0.1, Edge 155.0.4283.45 |
| Operating system | Windows 11 Pro |
| Tools | Browser DevTools, Postman, a spreadsheet, screenshots and recordings |

## Test Execution & Defect Dashboard

![Test execution and defect dashboard: passed and failed, results by area, defects by severity, and defects by stage](dashboard/test-results-dashboard.png)

| Chart | What it shows |
|---|---|
| Passed and failed | 42 of 72 test cases passed (58%) |
| Results by area | Passed and failed test cases for each of the nine test areas |
| Defects by severity | 7 High, 9 Medium, and 7 Low |
| Defects by stage and severity | 20 web defects and 3 API defects |

The charts are built from the CSV files in this repository (see [dashboard](dashboard)).

## Where to start

| If you want to... | Open |
|---|---|
| See the results in graphs | [dashboard](dashboard) |
| See the results and key findings | [docs/test-summary-report.md](docs/test-summary-report.md) |
| See how the testing was planned | [docs/test-plan.md](docs/test-plan.md) |
| See every defect with its severity | [defects/defects.csv](defects/defects.csv) |
| Read one defect in detail | [defects/reports](defects/reports) (one report per defect) |
| See every test case with its result | [test-cases/test-cases.csv](test-cases/test-cases.csv) |
| See the evidence for a defect | [evidence](evidence) (one folder per defect) |
| Re-run the important checks | [docs/regression-checklist.md](docs/regression-checklist.md) |
| Try the API requests | [postman](postman) |

## Highlights

| Defect | Severity | What it is |
|---|---|---|
| BUG-002 | High | An order can be completed with an empty cart |
| BUG-005 | High | Clicking a product opens a different product, or an error page, and the cart receives the clicked product (problem_user) |
| BUG-019 | High | The cart icon cannot receive the keyboard focus |
| BUG-024 | Medium | An item that does not exist stays in the saved cart and makes the checkout Overview page blank for the next user |
| BUG-001 | Low | The long login error is cut off in Chrome and Firefox |
| BUG-021 | Low | The API accepts an empty POST request and returns 201 Created |

## Repository structure

| Folder | Contents |
|---|---|
| [docs](docs) | Test plan, test summary report, and regression checklist (Markdown) |
| [test-cases](test-cases) | The 72 test cases (CSV) |
| [defects](defects) | The defect list (CSV) and a detailed report for each defect |
| [evidence](evidence) | Screenshots and recordings, one folder per defect |
| [postman](postman) | The Postman collection for the 10 API test cases |
| [dashboard](dashboard) | The results charts and the script that builds them from the CSV files |

## How I work

- I write the expected result before I run a test.
- One defect per root cause. Failed tests that share a cause are linked to one defect.
- Where no specification exists, the expected result is recorded as an assumption in the Notes column.
- A cause found in DevTools is called a possible cause until a before and after check confirms it.
- Every defect has steps, expected and actual results, severity, environment with browser versions, and evidence.
