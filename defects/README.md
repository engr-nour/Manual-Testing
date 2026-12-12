# Defects

| Item | What it is |
|---|---|
| [defects.csv](defects.csv) | All defects in one table: severity, related test cases, browsers, status, evidence folder, and the report |
| [reports](reports) | One detailed report for each defect: steps, expected and actual results, reproducibility, evidence, possible cause, workaround, and notes |

## Severity levels

| Severity | Meaning | Example |
|---|---|---|
| High | A purchase is blocked, money is affected, or the cart cannot be used | An order can be completed with an empty cart |
| Medium | A feature is broken, but a workaround exists or only some users are affected | Sorting does nothing for problem_user |
| Low | Cosmetic or minor, and the user can still complete the task | The long login error is cut off |

Severity follows the levels above. BUG-020 is listed with the status Retracted, because its retest showed that the Space key works, and it is not counted in the totals: 23 defects (7 High, 9 Medium, 7 Low).

## Reports

| ID | Severity | Title |
|---|---|---|
| [BUG-001](reports/BUG-001.md) | Low | Long login error text is cut off in Chrome and Firefox (and in Edge at 400 px width) |
| [BUG-002](reports/BUG-002.md) | High | An order can be completed with an empty cart (two ways to reproduce) |
| [BUG-003](reports/BUG-003.md) | Low | Checkout form has no input validation (symbols, numbers, letters in postal code, 100+ characters) |
| [BUG-004](reports/BUG-004.md) | Medium | problem_user sees the same dog image for all products |
| [BUG-005](reports/BUG-005.md) | High | Clicking a product opens a different product's details page, or an error page, and the cart receives the product that was clicked |
| [BUG-006](reports/BUG-006.md) | Medium | Sort dropdown has no effect for problem_user |
| [BUG-007](reports/BUG-007.md) | High | Add to cart does nothing for 3 of 6 products (problem_user and error_user) |
| [BUG-008](reports/BUG-008.md) | Medium | Remove on the Products page does nothing (problem_user and error_user) |
| [BUG-009](reports/BUG-009.md) | High | Text typed in Last Name goes into First Name as problem_user |
| [BUG-010](reports/BUG-010.md) | Medium | Last Name field does not accept typing as error_user |
| [BUG-011](reports/BUG-011.md) | Medium | Checkout accepts an empty Last Name as error_user |
| [BUG-012](reports/BUG-012.md) | High | Finish button does nothing as error_user, and the console shows an error |
| [BUG-013](reports/BUG-013.md) | High | Product prices differ from standard_user and change between page loads as visual_user |
| [BUG-014](reports/BUG-014.md) | Medium | Backpack shows a dog image as visual_user |
| [BUG-015](reports/BUG-015.md) | Low | Cart icon is below the header as visual_user |
| [BUG-016](reports/BUG-016.md) | Medium | Login takes about 5 seconds with no loading indicator as performance_glitch_user |
| [BUG-017](reports/BUG-017.md) | Low | Remove buttons stay on the Products page after Reset App State until the page is refreshed |
| [BUG-018](reports/BUG-018.md) | Medium | Keyboard focus is not visible on any element (text fields show only the typing caret) |
| [BUG-019](reports/BUG-019.md) | High | Cart icon cannot receive the keyboard focus, so the cart cannot be opened with the keyboard |
| [BUG-020](reports/BUG-020.md) | n/a | Add to cart ignores the Space key (withdrawn: a Console test showed Space activates the button) |
| [BUG-021](reports/BUG-021.md) | Low | POST /products/add accepts an empty body or {} and returns 201 Created |
| [BUG-022](reports/BUG-022.md) | Low | GET /products/abc returns 404 not found instead of an invalid-id error |
| [BUG-023](reports/BUG-023.md) | Low | PUT /products/1 response is missing 11 fields that the GET response contains |
| [BUG-024](reports/BUG-024.md) | Medium | Checkout Overview page goes blank when the saved cart holds a product id that does not exist |

Every defect has screenshots or recordings in this repository.
