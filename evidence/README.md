# Evidence

Screenshots and recordings, one folder per defect. File names follow the pattern `BUG-0XX-user-description-browser.png`, and the URL is visible in the pictures.

## Index

| Folder | Files | What it shows |
|---|---|---|
| [BUG-001](BUG-001) | 2 | Long login error cut off in Chrome and Firefox |
| [BUG-002](BUG-002) | 6 | Empty cart: the cart page and the Overview with a $0.00 total, in Chrome, Firefox, and Edge |
| [BUG-003](BUG-003) | 12 | Checkout form accepts symbols and 100 characters (filled form and Overview in Chrome, Firefox, and Edge) |
| [BUG-004](BUG-004) | 3 | problem_user sees the same dog photo on every product |
| [BUG-005](BUG-005) | 15 | Each click opens another product's page, and the Fleece Jacket opens ITEM NOT FOUND (id one higher than the product's own id) |
| [BUG-006](BUG-006) | 3 | Recordings: the sort dropdown has no effect for problem_user (Chrome, Firefox, Edge) |
| [BUG-007](BUG-007) | 9 | Add to cart does nothing for 3 of 6 products (error_user and problem_user screenshots, problem_user recording) |
| [BUG-008](BUG-008) | 5 | Remove does nothing on the Products page: error_user recordings in three browsers and problem_user screenshots; Remove works on the cart page |
| [BUG-009](BUG-009) | 6 | problem_user: Last Name cannot be entered. Recordings and Console screenshots in Chrome, Firefox, and Edge |
| [BUG-010](BUG-010) | 3 | error_user: Last Name field does not accept typing |
| [BUG-011](BUG-011) | 3 | error_user: the Overview opens with Last Name empty and no error |
| [BUG-012](BUG-012) | 3 | error_user: Finish does nothing, and the Console shows an error |
| [BUG-013](BUG-013) | 5 | visual_user prices compared with standard_user, and the Backpack price on the Products, details, cart, and checkout pages |
| [BUG-014](BUG-014) | 3 | visual_user: the Backpack shows a dog photo |
| [BUG-015](BUG-015) | 6 | visual_user: cart icon below the header, compared with standard_user |
| [BUG-016](BUG-016) | 12 | performance_glitch_user: recordings and screenshots (after the click, during the wait, the Products page) in Chrome, Firefox, and Edge |
| [BUG-017](BUG-017) | 9 | Remove buttons stay after Reset App State (three states in each browser) |
| [BUG-018](BUG-018) | 2 | Keyboard focus is not visible on any element: the outline rule in DevTools, and the Console focus log |
| [BUG-019](BUG-019) | 6 | Cart icon cannot receive the keyboard focus: its HTML and the Console test (BODY in all three browsers) |
| [BUG-020-retracted](BUG-020-retracted) | 1 | The Console test for BUG-020 |
| [BUG-021](BUG-021) | 2 | API: POST /products/add with {} and with an empty body returns 201 Created |
| [BUG-022](BUG-022) | 1 | API: GET /products/abc returns 404 |
| [BUG-023](BUG-023) | 2 | API: the GET response (60 lines) and the PUT response (15 lines) for /products/1 |
| [BUG-024](BUG-024) | 14 | Blank Overview page, the saved cart value, and the Reset App State workaround |

Every defect has screenshots or recordings. Recordings are .mp4 files, and GitHub shows them as downloadable files.
