# Postman collection

`dummyjson-api-tests.postman_collection.json` holds the requests for the 10 API test cases (TC-063 to TC-072) against https://dummyjson.com, plus the follow-up requests (the ones with a letter, such as TC-064b).

## How to use it

1. In Postman, choose Import and select the JSON file.
2. Open a request and click Send.
3. Each request has a description with the expected and the actual result.

DummyJSON simulates POST, PUT, and DELETE and stores nothing, so a later GET shows no change.
