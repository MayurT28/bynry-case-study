# Code Review & Debugging – Case Study Solution

## Identified Issues

### 1. Missing Input Validation
Original code assumed all fields existed in request payload.

Impact:
API crashes with 500 errors if fields missing.

Fix:
Added validation for required fields before processing.


### 2. SKU Uniqueness Not Enforced

Impact:
Duplicate SKUs allowed across platform.

Fix:
Added database check before product creation.


### 3. Multiple Commits Breaking Transaction Safety

Impact:
Product could be created without inventory if second commit fails.

Fix:
Used single transaction commit.


### 4. Float Used for Price Handling

Impact:
Floating-point precision errors in billing calculations.

Fix:
Used Decimal for currency-safe storage.


### 5. Optional Fields Not Handled Properly

Impact:
Application crashes when optional fields missing.

Fix:
Inventory creation made conditional.


### 6. No Negative Quantity Validation

Impact:
Invalid inventory values possible.

Fix:
Added validation check before insert.


### 7. No Rollback Handling

Impact:
Partial database writes possible during failures.

Fix:
Added rollback support.


### 8. No HTTP Status Codes

Impact:
Poor API usability and unclear responses.

Fix:
Added correct status responses (400, 409, 201, 500).


## Final Result

The corrected implementation ensures:

- transactional safety
- validation reliability
- SKU uniqueness enforcement
- currency-safe storage
- multi-warehouse compatibility
- production-grade error handling