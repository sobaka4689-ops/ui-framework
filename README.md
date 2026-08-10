## HTML Test Reports

The framework uses `pytest-html` to generate standalone HTML test reports.

### Generate HTML report

```bash
pytest --html=reports/report.html --self-contained-html
```

The generated report contains:

- Test results
- Passed/failed tests
- Execution duration
- Failure details
- Environment information
- Pytest metadata

The report is generated locally and can be opened directly in a browser.

### Generate report for a specific test layer

API:

```bash
pytest tests/api --html=reports/api-report.html --self-contained-html
```

UI:

```bash
pytest tests/ui --html=reports/ui-report.html --self-contained-html
```

Integration:

```bash
pytest tests/integration --html=reports/integration-report.html --self-contained-html
```

---

## Test Cases

### Authentication

| ID      | Test Case                      | Expected Result                 |
| ------- | ------------------------------ | ------------------------------- |
| AUTH-01 | Login with valid credentials   | User is successfully logged in  |
| AUTH-02 | Login with invalid credentials | Login is rejected               |
| AUTH-03 | Login with empty email         | Validation message is displayed |
| AUTH-04 | Login with empty password      | Validation message is displayed |
| AUTH-05 | Logout                         | User is logged out successfully |

### Products

| ID      | Test Case                      | Expected Result                          |
| ------- | ------------------------------ | ---------------------------------------- |
| PROD-01 | Retrieve products through API  | API returns product list with HTTP 200   |
| PROD-02 | Retrieve product by ID         | Correct product is returned              |
| PROD-03 | Create product through API     | Product is created successfully          |
| PROD-04 | Update product through API     | Product data is updated successfully     |
| PROD-05 | Delete product through API     | Product is deleted successfully          |
| PROD-06 | Search for an existing product | Matching product is displayed            |
| PROD-07 | Open product details           | Correct product information is displayed |
| PROD-08 | Add product to cart            | Product appears in the cart              |

### Cart

| ID      | Test Case                 | Expected Result                    |
| ------- | ------------------------- | ---------------------------------- |
| CART-01 | Add product to cart       | Product is added successfully      |
| CART-02 | Retrieve cart through API | Cart data is returned successfully |
| CART-03 | Change product quantity   | Quantity is updated in UI and API  |
| CART-04 | Calculate cart total      | Total matches expected value       |
| CART-05 | Remove product from cart  | Product is removed from UI and API |
| CART-06 | Remove all products       | Cart becomes empty                 |
| CART-07 | Proceed to checkout       | Checkout flow is opened            |

### Checkout

| ID       | Test Case                                | Expected Result                 |
| -------- | ---------------------------------------- | ------------------------------- |
| CHECK-01 | Submit billing address                   | Billing address is accepted     |
| CHECK-02 | Complete checkout with Bank Transfer     | Order is successfully completed |
| CHECK-03 | Complete checkout with Credit Card       | Order is successfully completed |
| CHECK-04 | Complete checkout with Cash on Delivery  | Order is successfully completed |
| CHECK-05 | Complete checkout with Buy Now Pay Later | Order is successfully completed |
| CHECK-06 | Complete checkout with Gift Card         | Order is successfully completed |

### UI/API Integration

| ID     | Test Case                                      | Expected Result                    |
| ------ | ---------------------------------------------- | ---------------------------------- |
| INT-01 | Compare API product data with UI               | UI data matches API response       |
| INT-02 | Update product through API and verify UI       | Updated product is displayed in UI |
| INT-03 | Create product through API and verify UI       | Created product is displayed in UI |
| INT-04 | Add product through UI and verify API cart     | Product exists in API cart         |
| INT-05 | Change cart quantity through UI and verify API | API contains updated quantity      |
| INT-06 | Remove product through UI and verify API       | Product is absent from API cart    |

---

## Test Stability

The project targets a public demo application. Some tests may occasionally fail because of application-side instability, asynchronous operations or temporary backend issues.

Flaky behavior is not hidden with mechanisms such as:

```bash
pytest || true
```

Failed tests remain visible in local and CI test reports.

The framework uses explicit Playwright waits and assertions where appropriate to reduce timing-related failures while keeping real test failures visible.
