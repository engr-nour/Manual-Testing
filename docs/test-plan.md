# Test Plan: SauceDemo & DummyJSON (Manual Testing)

Prepared by: Ahmed Nour | Date: December 10, 2026 | Testing period: October to December 2026 | Applications: https://www.saucedemo.com and https://dummyjson.com | Version: 1.3

## 1. Introduction

This plan describes how the SauceDemo web shop and the DummyJSON API are tested manually. Both are public practice sites with intentional bugs. The project has two goals: to practice real testing work (test cases, execution, defect reports, and documents), and to build a portfolio that shows the work.

**Objectives**

- Check that the main shopping flow works: login, browse, sort, cart, checkout, and purchase.
- Find defects in the four special test users, which are built to show problems.
- Check the site in three browsers and at different screen sizes and zoom levels.
- Check basic usability and keyboard access.
- Report every defect clearly enough for a developer to reproduce it.

## 2. Scope

**In scope**

- Login and logout, including invalid and locked-out users
- Products page, sorting, and the add and remove buttons
- Cart page
- Checkout form and purchase flow
- Special users: problem_user, error_user, visual_user, performance_glitch_user
- Cross-browser, small screen, and zoom checks
- Keyboard navigation, message clarity, and text readability
- Manual API testing with Postman, using https://dummyjson.com

**Out of scope**

- Test automation
- Load and performance testing beyond the login timing check
- Security testing
- Detailed accessibility audits, such as a full screen reader test and contrast measurements
- Mobile devices (only a narrow desktop window and the DevTools device mode are used)

## 3. Features to Be Tested

| Area | Test cases | Main risks |
|---|---|---|
| Login | TC-001 to TC-010 | Wrong errors, access after logout |
| Products page | TC-011 to TC-020 | Wrong sorting, prices, or images |
| Cart | TC-021 to TC-028 | Lost items, wrong badge count |
| Checkout form | TC-029 to TC-038 | Missing validation |
| Full purchase flow | TC-039 to TC-043 | Wrong totals, empty orders |
| Special users | TC-044 to TC-051 | Broken buttons, forms, images, prices, and speed |
| Cross-browser and UI | TC-052 to TC-057 | Layout and text differences between browsers and sizes |
| Usability and accessibility | TC-058 to TC-062 | Keyboard access, readability, unclear messages |
| API testing (DummyJSON) | TC-063 to TC-072 | Wrong status codes, missing validation, incomplete responses |

## 4. Test Approach

All testing is manual. The same steps are used for every test case:

1. Explore the feature first, because there is no specification.
2. Write the test case, including the **expected result before running it**.
3. Run the test, then write what actually happened, not only that it matched.
4. Mark the result Pass or Fail, with a screenshot for failures.
5. Log a defect, with one report per root cause.

**Techniques used**

- Positive and negative testing (valid and invalid input)
- Boundary and edge cases (empty fields, very long text, special characters)
- Comparison testing (special users compared with standard_user, and browsers compared with each other)
- Exploratory checks with DevTools (Console, Elements, Network, and Local Storage), to look for a possible cause
- Retesting of defects across browsers

**Rules**

- A test is marked **Fail** whenever the result does not match the expected result, including cosmetic problems such as cut-off text. The rule is the same for every test.
- Where no specification exists, the expected result is an assumption. It is written in the Notes column of the test case.
- Failed tests that share a root cause are linked to one defect, so one defect is not reported many times.
- A possible cause found in DevTools is called a *possible cause*, and is never presented as confirmed until a before and after check confirms it.
- A defect that a later test shows is not a defect is marked Retracted and kept in the record. It is not counted.

## 5. Test Environment and Data

| Item | Details |
|---|---|
| Applications | https://www.saucedemo.com and https://dummyjson.com |
| Browsers | Chrome 154.0.8037.97, Firefox 157.0.1, Edge 155.0.4283.45 (all 64-bit) |
| Operating system | Windows 11 Pro |
| Screen sizes | Desktop, about 400 px phone width |
| Zoom levels | 50%, 100%, 200% |
| Tools | Spreadsheet for test cases and defects, browser DevTools, screenshots and recordings, Postman (for the API stage) |
| API under test | https://dummyjson.com (a public practice API that simulates changes and stores nothing) |

**Test users** (password for all: secret_sauce)

| User | Purpose |
|---|---|
| standard_user | Main user, the baseline for comparison |
| locked_out_user | Locked account message |
| problem_user | Images, sorting, buttons, form fields |
| error_user | Errors on add, remove, and finish |
| visual_user | Layout, prices, and appearance |
| performance_glitch_user | Slow login |

**Test data:** valid and invalid logins, empty fields, special characters, numbers, letters in the postal code, and text of 100 or more characters.

**Saved state:** the shopping cart is saved in the browser (Local Storage key `cart-contents`). Leftover items from one user can change another user's results, so the saved data is cleared between sessions.

## 6. Defect Management

Every defect gets an ID (BUG-001, BUG-002, and so on) and these fields: title, steps to reproduce, expected result, actual result, severity, reproducibility, environment, related test cases, and screenshots.

**Severity levels**

| Severity | Meaning | Example |
|---|---|---|
| High | A purchase is blocked, money is affected, or the cart cannot be used | An order can be completed with an empty cart |
| Medium | A feature is broken, but a workaround exists or only some users are affected | Sorting does nothing for problem_user |
| Low | Cosmetic or minor, and the user can still complete the task | The long login error is cut off |

Severity is assigned using these levels.

## 7. Entry and Exit Criteria

**Entry criteria**

- The site is reachable, and all test users can log in.
- The test case sheet and the defect sheet are ready.
- The browsers are installed and their versions are recorded.

**Exit criteria**

- All planned test cases have been run.
- Every failed test is linked to a defect with evidence.
- High-severity defects are retested in the browsers where they apply.
- The test summary report and the regression checklist are written.

## 8. Schedule and Status

Testing period: October to December 2026.

| Stage | Work | Planned test cases | Status |
|---|---|---|---|
| 1 | Login | 10 | Done |
| 2 | Products page | 10 | Done |
| 3 | Cart | 8 | Done |
| 4 | Checkout form | 10 | Done |
| 5 | Full purchase flow | 5 | Done |
| 6 | Special users (risky features only) | 8 | Done |
| 7 | Cross-browser and UI | 6 | Done |
| 8 | Usability and basic accessibility | 5 | Done |
| 9 | Test documents: summary report, regression checklist, test plan | 3 documents | Done |
| 10 | Manual API testing with Postman | 10 | Done |

The 10 stages produced 72 test cases (42 passed, 30 failed) and 23 defects. Details are in the test summary report.

## 9. Deliverables

- Test cases (72)
- Defect list (23 defects), with screenshots and recordings
- Test summary report
- Regression checklist
- This test plan
- Postman collection for the API test cases

## 10. Risks and Assumptions

| Risk or assumption | Effect | How it is handled |
|---|---|---|
| No specification exists | Some expected results rest on assumptions | Each assumption is written in Notes |
| The site is a practice site that may change | Results may differ later | Record the date and browser versions for each run |
| Speed depends on the internet connection | Timing results vary | Each timing is repeated and all numbers are recorded |
| The browser saves the cart | One user's leftover items can change another user's results | Clear the saved data between sessions |

## 11. Roles

Ahmed Nour writes and runs the test cases, reports the defects, and writes the documents.

