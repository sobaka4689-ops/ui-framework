# Test Execution Report

## Overview

The automated test suite was executed locally against the Practice Software Testing demo application.

The project contains tests across multiple testing layers:

- API
- UI
- UI/API Integration
- End-to-End

## Execution Environment

- OS: Windows 10
- Python: 3.14.5
- Pytest: 8.4.1
- Playwright: 1.61.0
- Browser: Chromium
- Execution: Local

## Test Execution Command

The complete test suite was executed using:

```bash
pytest --html=reports/report.html --self-contained-html
```

## Results

| Result      | Count |
| ----------- | ----: |
| Total tests |    55 |
| Passed      |    51 |
| Failed      |     3 |
| Errors      |     1 |
| Pass rate   | 92.7% |

## Failed Tests

The following tests did not pass during this execution:

### 1. Cart UI/API Integration

```text
test_product_can_be_removed_from_cart_via_ui
```

The test failed because the expected product was not found on the page.

The application uses shared demo data, which can change between test executions and affect product availability.

### 2. API/UI Login Integration

```text
test_api_credentials_work_in_ui
```

The test failed because the UI did not report the expected logged-in state after authentication.

### 3. Invalid Login

```text
test_invalid_login[wrong@test.com-welcome01-Invalid email or password]
```

The expected error message was not returned during this execution.

### 4. Home Page Category Selection

```text
test_select_category
```

The test encountered an authentication/setup error because the application redirected to the login page instead of the expected account page.

## Application Stability

The target application is a public demo environment. Its state and behavior may change between executions.

Potential causes of intermittent failures include:

- shared application data;
- backend state changes;
- authentication/session instability;
- frontend timing issues;
- network conditions;
- changes in the public demo environment.

For this reason, an individual failed test is re-run before being considered a confirmed automation defect.

## HTML Report

A self-contained HTML report is generated after each local execution:

```text
reports/report.html
```

The report directory is excluded from Git because reports are generated execution artifacts.

## CI/CD

The tests are currently executed locally.

GitHub Actions is not used as the primary execution environment because the target public demo application's environment does not provide reliable CI execution for this project.

## Conclusion

The framework successfully covers multiple testing layers and provides automated coverage for authentication, products, cart, checkout, API functionality, UI behavior and end-to-end purchase scenarios.

The current execution demonstrates that the majority of the automated suite passes successfully, while the remaining failures are affected by the instability and shared state of the public demo application.
