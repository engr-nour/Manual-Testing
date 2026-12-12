# Regression Checklist: SauceDemo & DummyJSON (Manual Testing)

Prepared by: Ahmed Nour | Date: December 10, 2026 | Applications: https://www.saucedemo.com and https://dummyjson.com | Based on test cases TC-001 to TC-072 and defects BUG-001 to BUG-024 (BUG-020 retracted)

| Run details | Baseline |
|---|---|
| Tester | Ahmed Nour |
| Date | December 10, 2026 |
| Build or version | Live sites on the test date |
| Browser and version | Chrome 154.0.8037.97, Firefox 157.0.1, Edge 155.0.4283.45 |
| Operating system | Windows 11 Pro |

## 1. How to Use This Checklist

- Run it after every bug fix, and before any release. Copy the file for each run and update the run details.
- Always run **Priority 1** and **Priority 2**. Run **Priority 3** when time allows.
- Use `standard_user` / `secret_sauce` unless the row names another user. Start each check from a fresh login with an empty cart, and clear the saved site data between users (the cart is saved in the browser).
- Write **Pass** or **Fail** in the Result column. For every Fail, write the bug ID (a new one if needed) and attach a screenshot with the URL visible.
- Run Priority 1 and Priority 2 in Chrome first, then repeat the Priority 2 login, products, and checkout checks in Firefox and Edge. Run the API rows in Postman, against https://dummyjson.com.

## 2. Priority 1: Retest of High-Severity Defects

These defects blocked a purchase, gave wrong prices, or made the cart unreachable. Retest them first after any fix.

| # | Bug | User | Steps | Expected result | Result |
|---|---|---|---|---|---|
| 1 | BUG-002 | standard_user | Empty cart, click Checkout, fill the form, Continue, Finish | The user cannot complete an order with an empty cart, or a message says the cart is empty | |
| 2 | BUG-002 | standard_user | Complete a normal order, click the browser's Back button, then Finish | A second order cannot be placed, and no second "Thank you" page opens | |
| 3 | BUG-007 | problem_user, error_user | Click Add to cart on all 6 products | All 6 buttons change to Remove, and the badge shows 6 | |
| 4 | BUG-009 | problem_user | At checkout, type Ahmed in First Name and Ali in Last Name | Ali appears in Last Name, and First Name still shows Ahmed | |
| 5 | BUG-012 | error_user | Add the Backpack, complete the form, Continue, then Finish | The Checkout Complete page opens with "Thank you for your order!" | |
| 6 | BUG-013 | visual_user | Compare all 6 product prices with standard_user | Prices are the same: 29.99, 9.99, 15.99, 49.99, 7.99, 15.99 | |
| 7 | BUG-019 | standard_user | Using only the keyboard, press Tab through the Products page, then run `document.querySelector('.shopping_cart_link').focus(); document.activeElement.tagName` in the Console | The cart icon receives focus, and Enter opens the cart (the Console prints A, not BODY) | |
| 8 | BUG-005 | problem_user | Click each product name on the Products page. On the page that opens, click Add to cart, then open the cart | Each product opens its own details page, and the cart holds the product the page shows | |

## 3. Priority 2: Core Flows

These checks passed in the original run. They protect the main shopping path from new problems.

| # | Area | Test case | Check | Expected result | Result |
|---|---|---|---|---|---|
| 1 | Login | TC-001 | Log in with valid credentials | The Products page opens (inventory.html) | |
| 2 | Login | TC-004, 005, 006 | Log in with an empty username, an empty password, and both empty | An error message appears each time, and the user stays on the login page | |
| 3 | Login | TC-007 | Log in as locked_out_user | An error says the user has been locked out | |
| 4 | Login | TC-010 | Log out, then click the browser's Back button | The products page is not shown, and a message says you must be logged in | |
| 5 | Products | TC-011, 012 | Look at the Products page | 6 products, each with an image, name, description, and price | |
| 6 | Products | TC-013 to 016 | Sort by Name (A to Z, Z to A) and Price (low to high, high to low) | Each sort gives the correct order | |
| 7 | Products | TC-017, 018, 019 | Add one item, remove it, then add three items | The buttons and the badge update correctly each time | |
| 8 | Cart | TC-021, 022 | Open the cart, then remove an item from it | Items show correct names and prices, and Remove updates the list and the badge | |
| 9 | Cart | TC-023, 024 | Click Continue Shopping, then refresh the cart with F5 | The items stay in the cart | |
| 10 | Checkout | TC-030, 031, 032 | Leave each form field empty, one at a time | The matching "is required" error appears, and the user stays on the form | |
| 11 | Checkout | TC-029 | Fill the form with valid data and click Continue | The Overview page opens with the correct items | |
| 12 | Checkout | TC-038, 041 | Click Cancel on the form and on the Overview page | The cart page opens, and the items are unchanged | |
| 13 | Purchase | TC-039 | Complete a purchase with one item | The Checkout Complete page shows "Thank you for your order!" | |
| 14 | Purchase | TC-040 | Buy three items | Item total equals the sum of prices, and Item total + Tax = Total | |
| 15 | Purchase | TC-042 | Click Back Home after an order | The cart is empty, the badge is gone, and all buttons show Add to cart | |
| 16 | API | TC-063, 064 | GET /products/1, then GET /products | Status 200 OK with a JSON body. The list has products, total, skip, and limit | |
| 17 | API | TC-065 | GET /products/999999 | Status 404 Not Found, a "not found" message, and no product data | |
| 18 | API | TC-066 | GET /products/search?q=phone, then q=zzzzzz | Status 200 OK. The first search returns results related to "phone", and the second returns an empty list with total 0 | |
| 19 | API | TC-067, 070 | POST /products/add with a title, then DELETE /products/1 | POST returns 201 Created with a new id. DELETE returns 200 OK with isDeleted true | |
| 20 | API | TC-072 | GET /products/1 three times, and open the response Headers tab | Content-Type is application/json, and the times are under 1 second (assumed limit) | |

## 4. Priority 3: Retest of Medium and Low Defects

| # | Bug | User | Check | Expected result | Result |
|---|---|---|---|---|---|
| 1 | BUG-001 | standard_user | Log in with a wrong password, in Chrome, Firefox, and Edge, and at 400 px width | The full error message is readable in every browser and size | |
| 2 | BUG-003 | standard_user | Enter symbols, numbers, and 100+ characters in the checkout name fields | A validation error appears (assumed rule: needs confirmation) | |
| 3 | BUG-004 | problem_user | Look at the product images on the Products page | Each product shows its own correct image | |
| 4 | BUG-006 | problem_user | Change the sort option | The product order changes as selected | |
| 5 | BUG-008 | problem_user, error_user | Add an item, then click Remove on the Products page | The button returns to Add to cart, and the badge goes down | |
| 6 | BUG-010 | error_user | Type in the Last Name field | The text appears in Last Name | |
| 7 | BUG-011 | error_user | Leave Last Name empty and click Continue | An error says Last Name is required | |
| 8 | BUG-014, 015 | visual_user | Compare the Backpack image and the cart icon position with standard_user | The image is the Backpack, and the cart icon is in the same place | |
| 9 | BUG-016 | performance_glitch_user | Time the login 3 times | The Products page opens within 3 seconds (assumed limit), or a loading indicator is shown | |
| 10 | BUG-017 | standard_user | Add an item, then use Reset App State | The badge disappears, and the buttons return to Add to cart without a refresh | |
| 11 | BUG-018 | standard_user | Press Tab to each button, link, and the sort dropdown on the login, Products, cart, and checkout pages | The focus is clearly visible on every element | |
| 12 | BUG-021 | API (Postman) | POST /products/add with an empty body, then with {} | A validation error (assumed, for example 400) saying the data is missing | |
| 13 | BUG-022 | API (Postman) | GET /products/abc | An invalid-id error (assumed, for example 400), not a "not found" error | |
| 14 | BUG-023 | API (Postman) | PUT /products/1 with a new title, then compare its fields with GET /products/1 | The response contains every field of the GET response (22 fields), not only 11 | |
| 15 | BUG-024 | problem_user, then standard_user | Clear site data. As problem_user, click the Fleece Jacket (ITEM NOT FOUND page) and click Add to cart. Log out, log in as standard_user, open Checkout, fill valid data, and click Continue. Then click Reset App State and open Checkout again | The Overview opens, or a message explains the invalid item. The page is not blank, and the checkout opens after Reset App State | |

## 5. Cross-Browser Quick Check

Repeat these in Chrome, Firefox, and Edge at 100% zoom.

| Check | Chrome | Firefox | Edge |
|---|---|---|---|
| Login works, and the wrong-password error is fully readable | | | |
| Products page shows 6 images, and the sort order is correct | | | |
| Add to cart and Remove update the button and the badge | | | |
| Checkout error and the Overview totals look the same | | | |
| Purchase completes with the thank-you message | | | |

## 6. Sign-Off

| Item | Value |
|---|---|
| Priority 1 passed | __ of 8 |
| Priority 2 passed | __ of 20 |
| Priority 3 passed | __ of 15 |
| New bugs found | |
| Decision (release, or fix first) | |

A release should wait if any Priority 1 or Priority 2 check fails.
