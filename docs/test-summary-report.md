# Test Summary Report: SauceDemo & DummyJSON (Manual Testing)

Prepared by: Ahmed Nour | Report date: December 10, 2026 | Testing period: October to December 2026 | Applications under test: https://www.saucedemo.com and https://dummyjson.com | Test type: Manual functional, usability, basic accessibility, and manual API testing

## 1. Overview

This report summarizes the manual testing of the SauceDemo web shop and the DummyJSON API. The goal was to practice real testing work: write test cases, run them, and report defects with clear evidence. In total, **72 test cases** were written and run across 9 areas. **42 passed and 30 failed**. The failures trace back to **23 distinct defects**, so the number of failed tests is much larger than the number of real problems.

## 2. Scope

**In scope:** login, products page and sorting, cart, checkout form, full purchase flow, the four special test users (problem_user, error_user, visual_user, performance_glitch_user), cross-browser and responsive checks, keyboard navigation, message clarity, and manual API testing with Postman (DummyJSON).

**Out of scope:** test automation, load testing, security testing, and detailed accessibility audits.

## 3. Test Environment

| Item | Details |
|---|---|
| Applications | https://www.saucedemo.com (public demo site) and https://dummyjson.com (public practice API) |
| Browsers | Chrome 154.0.8037.97, Firefox 157.0.1, Edge 155.0.4283.45 (all 64-bit) |
| Operating system | Windows 11 Pro |
| Screen sizes | Desktop, about 400 px (phone width), zoom 50%, 100%, 200% |
| Users | standard_user, locked_out_user, problem_user, error_user, visual_user, performance_glitch_user |
| Tools | Spreadsheet for test cases and defects, browser DevTools, screenshots and recordings, Postman (API stage, using https://dummyjson.com) |

## 4. Results Summary

| Metric | Count |
|---|---|
| Test cases run | 72 |
| Passed | 42 |
| Failed | 30 |
| Pass rate | 58% |
| Defects found | 23 |

A test was marked **Fail** whenever the result did not match the expected result, including cosmetic problems such as cut-off text. The same rule was used for every test.

### Results by area

| Area | Test cases | Passed | Failed |
|---|---|---|---|
| Login (TC-001 to TC-010) | 10 | 6 | 4 |
| Products page (TC-011 to TC-020) | 10 | 10 | 0 |
| Cart (TC-021 to TC-028) | 8 | 7 | 1 |
| Checkout form (TC-029 to TC-038) | 10 | 6 | 4 |
| Full purchase flow (TC-039 to TC-043) | 5 | 4 | 1 |
| Special users (TC-044 to TC-051) | 8 | 0 | 8 |
| Cross-browser and UI (TC-052 to TC-057) | 6 | 2 | 4 |
| Usability and accessibility (TC-058 to TC-062) | 5 | 0 | 5 |
| API testing (TC-063 to TC-072) | 10 | 7 | 3 |
| **Total** | **72** | **42** | **30** |

## 5. Defects Summary

| Severity | Count | Defects |
|---|---|---|
| High | 7 | BUG-002, BUG-005, BUG-007, BUG-009, BUG-012, BUG-013, BUG-019 |
| Medium | 9 | BUG-004, BUG-006, BUG-008, BUG-010, BUG-011, BUG-014, BUG-016, BUG-018, BUG-024 |
| Low | 7 | BUG-001, BUG-003, BUG-015, BUG-017, BUG-021, BUG-022, BUG-023 |
| **Total** | **23** | |

### Defect list

| ID | Severity | Title | Related tests |
|---|---|---|---|
| BUG-001 | Low | Long login error text is cut off in Chrome and Firefox (and in Edge at 400 px) | TC-002, 003, 009, 010, 052, 055, 056, 061, 062 |
| BUG-002 | High | An order can be completed with an empty cart (two ways to reproduce) | TC-027, 043 |
| BUG-003 | Low | Checkout form has no input validation (symbols, numbers, letters in postal code, 100+ characters) | TC-034 to 037 |
| BUG-004 | Medium | problem_user sees the same dog image for all products | TC-044 |
| BUG-005 | High | problem_user: clicking a product opens a different product's details page, or an error page, and the cart receives the product that was clicked | TC-044 |
| BUG-006 | Medium | Sort dropdown has no effect for problem_user | TC-045 |
| BUG-007 | High | Add to cart does nothing for 3 of 6 products (problem_user and error_user) | TC-046, 048 |
| BUG-008 | Medium | Remove on the Products page does nothing (problem_user and error_user) | TC-046, 048 |
| BUG-009 | High | problem_user: text typed in Last Name goes into First Name | TC-047 |
| BUG-010 | Medium | error_user: Last Name field does not accept typing | TC-049 |
| BUG-011 | Medium | error_user: checkout accepts an empty Last Name | TC-049 |
| BUG-012 | High | error_user: Finish button does nothing, console shows an error | TC-049 |
| BUG-013 | High | visual_user: all product prices differ from standard_user and change between page loads | TC-050 |
| BUG-014 | Medium | visual_user: Backpack shows a dog image | TC-050 |
| BUG-015 | Low | visual_user: cart icon is in a different position | TC-050 |
| BUG-016 | Medium | performance_glitch_user: login takes about 5 seconds with no loading indicator | TC-051 |
| BUG-017 | Low | Remove buttons stay on screen after Reset App State until the page is refreshed | TC-057 |
| BUG-018 | Medium | Keyboard focus is not visible on any element (text fields show only the typing caret) | TC-058, 059, 060 |
| BUG-019 | High | Cart icon cannot receive the keyboard focus, so the cart cannot be opened with the keyboard | TC-059 |
| BUG-021 | Low | API: POST /products/add accepts an empty body or {} and returns 201 Created | TC-068 |
| BUG-022 | Low | API: GET /products/abc returns 404 "not found" instead of an invalid-id error | TC-071 |
| BUG-023 | Low | API: PUT /products/1 response is missing 11 fields that the GET response contains | TC-069 |
| BUG-024 | Medium | Checkout Overview page goes blank when the saved cart holds an item that does not exist (ITEM NOT FOUND added as problem_user, then checkout as standard_user) | Found while checking BUG-005 |

## 6. Key Findings

1. **The cart and checkout accept an empty order (BUG-002).** An order can be finished with nothing in the cart, either by going straight to checkout or by using the browser's Back button after a finished order. The site shows "Thank you for your order!" both times. This is the most important business risk found.
2. **The standard user flow works well.** The Products page passed all 10 tests, and sorting, prices, tax, and totals were correct in all three browsers.
3. **The special users expose serious problems.** All 8 special-user tests failed. Add to cart, Remove, form fields, the Finish button, product images, and prices behave wrongly for these accounts.
4. **One cosmetic bug caused 9 failed tests (BUG-001).** The long login error is cut off. Testing in DevTools showed that setting `padding-left` to 0 on the error container makes the text fully readable. This is a possible cause, not a confirmed one.
5. **Keyboard access has gaps.** No element shows a visible keyboard focus (text fields show only the typing caret), and the cart icon cannot receive the keyboard focus in any of the three browsers, so a keyboard-only user cannot reach the cart.
6. **Form validation is missing.** Symbols, numbers, and very long text are accepted in the checkout name fields.
7. **The API checks found only low-severity issues.** On DummyJSON, 7 of 10 API tests passed. POST, PUT, and DELETE returned success, but later GET requests showed no change, because the API only simulates changes. The failures were an empty POST accepted (BUG-021), an invalid id answered with a 404 (BUG-022), and a PUT response that leaves out 11 fields (BUG-023).
8. **A bad item in the saved cart can break checkout for other users (BUG-005 and BUG-024).** As problem_user, a click can open a page that does not exist and still add an item to the cart. The cart is saved in the browser, so the next user in the same browser gets a blank Overview page until the saved data is cleared (the Reset App State menu item clears it).

## 7. Scope Notes

- Both applications are practice sites built with intentional defects. The results show the testing approach and the findings on those sites.
- Where no specification exists, expected results are recorded as assumptions in the Notes column of the test cases (name rules, postal code rules, the cart after logout, and the 3-second login limit).
- Severity follows the levels defined in the Test Plan.
- All browser-testable defects were reproduced in Chrome, Firefox, and Edge (BUG-001 in Edge at 400 px width).
- The cart is saved in the browser (Local Storage key `cart-contents`), so saved data was cleared between sessions. Checking this saved data is how BUG-024 was found.
- API testing used https://dummyjson.com, which simulates POST, PUT, and DELETE and stores nothing, so those expected results follow its documented behavior. API response times are recorded as observations, because no time specification exists.

## 8. Conclusion and Recommendation

The standard shopping flow is usable, but the site is **not ready for release** because of the 7 high-severity defects, especially BUG-002 (empty orders), BUG-012 and BUG-007 (purchase blocked for some users), BUG-013 (wrong prices), BUG-005 (a different product is added to the cart), and BUG-019 (cart unreachable by keyboard). After the fixes, the high-severity defects should be retested first, followed by a regression run of the key flows: login, add to cart, checkout, and Finish. The API checks (Stage 10) found only low-severity issues (BUG-021 to BUG-023).
