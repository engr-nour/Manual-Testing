# Test cases

`test-cases.csv` holds the 72 test cases (TC-001 to TC-072). It opens in Excel or Google Sheets, and GitHub shows it as a table.

| Column | Meaning |
|---|---|
| ID | TC-001 to TC-072 |
| Area | The part of the product the test belongs to |
| Title | What the test checks |
| Precondition | The state that must be true before the test starts |
| Steps | The actions performed |
| Test Data | Values entered or selected |
| Expected Result | Written before the test was run |
| Actual Result | What really happened |
| Status | Pass or Fail |
| Notes | Assumptions, related defect IDs, and observations |

| Area | Test cases | Passed | Failed |
|---|---|---|---|
| Login | TC-001 to TC-010 | 6 | 4 |
| Products | TC-011 to TC-020 | 10 | 0 |
| Cart | TC-021 to TC-028 | 7 | 1 |
| Checkout form | TC-029 to TC-038 | 6 | 4 |
| Purchase flow | TC-039 to TC-043 | 4 | 1 |
| Special users | TC-044 to TC-051 | 0 | 8 |
| Cross-browser and UI | TC-052 to TC-057 | 2 | 4 |
| Usability and accessibility | TC-058 to TC-062 | 0 | 5 |
| API | TC-063 to TC-072 | 7 | 3 |

Where no specification exists, the expected result is an assumption, and the Notes column says so. A test is marked Fail whenever the result does not match the expected result, including cosmetic problems such as cut-off text.
