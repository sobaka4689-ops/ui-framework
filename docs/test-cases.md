# Test Cases

## 1. API Tests

### Authentication

| ID           | Test Case                                       | Expected Result                             |
| ------------ | ----------------------------------------------- | ------------------------------------------- |
| API-AUTH-001 | Login with valid credentials                    | API returns `200` and access token          |
| API-AUTH-002 | Login with invalid credentials                  | API rejects authentication request          |
| API-AUTH-003 | Access protected endpoint without authorization | API returns unauthorized/forbidden response |

### Products

| ID           | Test Case                                   | Expected Result                       |
| ------------ | ------------------------------------------- | ------------------------------------- |
| API-PROD-001 | Retrieve all products                       | API returns `200` and product list    |
| API-PROD-002 | Retrieve product by ID                      | API returns `200` and correct product |
| API-PROD-003 | Create a product                            | API creates product successfully      |
| API-PROD-004 | Update a product                            | API updates product data              |
| API-PROD-005 | Delete product without required permissions | API rejects request                   |

### Cart

| ID           | Test Case                         | Expected Result               |
| ------------ | --------------------------------- | ----------------------------- |
| API-CART-001 | Retrieve user's cart              | API returns cart successfully |
| API-CART-002 | Create a cart                     | API creates cart successfully |
| API-CART-003 | Update product quantity in cart   | API updates quantity          |
| API-CART-004 | Delete cart                       | API removes cart successfully |
| API-CART-005 | Access cart without authorization | API rejects request           |

### Users

| ID           | Test Case                                   | Expected Result                |
| ------------ | ------------------------------------------- | ------------------------------ |
| API-USER-001 | Retrieve users without required permissions | API returns forbidden response |

---

## 2. UI Tests

### Login

| ID           | Test Case                    | Expected Result                                  |
| ------------ | ---------------------------- | ------------------------------------------------ |
| UI-LOGIN-001 | Login with valid credentials | User is redirected to account page               |
| UI-LOGIN-002 | Login with invalid email     | Error message is displayed                       |
| UI-LOGIN-003 | Login with invalid password  | Error message is displayed                       |
| UI-LOGIN-004 | Submit empty email           | Email validation message is displayed            |
| UI-LOGIN-005 | Submit empty password        | Password validation message is displayed         |
| UI-LOGIN-006 | Submit empty login form      | Required field validation messages are displayed |
| UI-LOGIN-007 | Logout from account          | User is logged out                               |

### Home Page

| ID          | Test Case                       | Expected Result                               |
| ----------- | ------------------------------- | --------------------------------------------- |
| UI-HOME-001 | Search for existing product     | Matching product is displayed                 |
| UI-HOME-002 | Search for non-existing product | No matching products are displayed            |
| UI-HOME-003 | Display product list            | Products are displayed                        |
| UI-HOME-004 | Verify product names            | Product names are displayed correctly         |
| UI-HOME-005 | Select product category         | Products from selected category are displayed |
| UI-HOME-006 | Verify product count            | Number of displayed products is correct       |

### Product Page

| ID          | Test Case                  | Expected Result                    |
| ----------- | -------------------------- | ---------------------------------- |
| UI-PROD-001 | Open product page          | Product page is displayed          |
| UI-PROD-002 | Verify product name        | Correct product name is displayed  |
| UI-PROD-003 | Verify product price       | Correct product price is displayed |
| UI-PROD-004 | Verify product description | Correct description is displayed   |
| UI-PROD-005 | Add product to cart        | Product is added to cart           |
| UI-PROD-006 | Open out-of-stock product  | Product is marked as unavailable   |
| UI-PROD-007 | Increase product quantity  | Quantity increases                 |
| UI-PROD-008 | Decrease product quantity  | Quantity decreases                 |

### Cart

| ID          | Test Case                | Expected Result               |
| ----------- | ------------------------ | ----------------------------- |
| UI-CART-001 | Add product to cart      | Product appears in cart       |
| UI-CART-002 | Verify cart total        | Total is calculated correctly |
| UI-CART-003 | Remove product from cart | Product is removed            |
| UI-CART-004 | Remove all products      | Cart becomes empty            |
| UI-CART-005 | Change product quantity  | Cart quantity is updated      |
| UI-CART-006 | Proceed to checkout      | Checkout flow is opened       |

### Checkout

| ID              | Test Case                                 | Expected Result             |
| --------------- | ----------------------------------------- | --------------------------- |
| UI-CHECKOUT-001 | Submit valid billing address              | Billing address is accepted |
| UI-CHECKOUT-002 | Complete checkout using Bank Transfer     | Order is completed          |
| UI-CHECKOUT-003 | Complete checkout using Credit Card       | Order is completed          |
| UI-CHECKOUT-004 | Complete checkout using Cash on Delivery  | Order is completed          |
| UI-CHECKOUT-005 | Complete checkout using Buy Now Pay Later | Order is completed          |
| UI-CHECKOUT-006 | Complete checkout using Gift Card         | Order is completed          |

---

## 3. Integration Tests

### UI → API Cart Integration

| ID           | Test Case                                                     | Expected Result                     |
| ------------ | ------------------------------------------------------------- | ----------------------------------- |
| INT-CART-001 | Add product through UI and retrieve cart through API          | API cart contains added product     |
| INT-CART-002 | Change cart quantity through UI and retrieve cart through API | API reflects updated quantity       |
| INT-CART-003 | Remove product through UI and verify through API              | API cart no longer contains product |
| INT-CART-004 | Change quantity and verify cart total through API             | API total reflects updated quantity |
| INT-CART-005 | Remove all products through UI and verify through API         | API cart is empty                   |

### UI ↔ API Products Integration

| ID           | Test Case                                        | Expected Result                  |
| ------------ | ------------------------------------------------ | -------------------------------- |
| INT-PROD-001 | Open product in UI and compare with API response | UI product data matches API      |
| INT-PROD-002 | Update product through API and open it in UI     | UI displays updated product data |

### API → UI Authentication Integration

| ID           | Test Case                                                        | Expected Result                           |
| ------------ | ---------------------------------------------------------------- | ----------------------------------------- |
| INT-AUTH-001 | Authenticate through API credentials and verify login through UI | Valid credentials allow UI authentication |

---

## 4. End-to-End Tests

| ID      | Test Case                                    | Expected Result                                                |
| ------- | -------------------------------------------- | -------------------------------------------------------------- |
| E2E-001 | Guest user adds product to cart              | Product is added successfully                                  |
| E2E-002 | Guest user attempts to checkout              | Guest user is prevented from completing checkout               |
| E2E-003 | Complete purchase flow as authenticated user | Product is purchased successfully                              |
| E2E-004 | Search for product and complete purchase     | Search → Product → Cart → Checkout flow completes successfully |

---

## 5. Test Execution

The complete test suite can be executed locally with:

```bash
pytest
```

HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

The current project contains **55 automated tests** covering API, UI, integration and end-to-end scenarios.

Because the application is a public demo environment, some tests may occasionally fail because of application-side instability, timing issues or changing demo data. Failed tests should therefore be re-run to distinguish application/environment instability from actual automation defects.

The test suite is intended to be executed **locally**. GitHub Actions is not used as the primary execution environment because the target demo application's environment/configuration prevents reliable CI execution.

---

## 6. Test Result

Example local execution:

```text
55 tests collected
51 passed
3 failed
1 error
```

The failures observed during execution were related to the instability/state of the public demo application rather than a complete failure of the automation framework.

HTML execution reports are generated locally in:

```text
reports/report.html
```

The `reports/` directory is excluded from Git because generated test reports are execution artifacts rather than source files.
