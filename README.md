# Practice Software Testing — Test Automation Framework

Test automation framework for testing the Practice Software Testing demo application.

The project is built with **Python, Pytest, Playwright and Requests** and follows the **Page Object Model (POM)** approach for UI automation.

The framework includes **UI tests, API tests, UI/API integration tests and end-to-end scenarios**.

## Tech Stack

- Python 3.12+
- Pytest
- Playwright
- pytest-playwright
- Requests
- Allure
- Faker
- python-dotenv
- GitHub Actions

## Project Structure

```text
ui_framework/
│
├── api/
│   ├── auth_api.py
│   ├── cart_api.py
│   ├── products_api.py
│   └── users_api.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── fixtures/
│   └── data.py
│
├── locators/
│   ├── cart_locators.py
│   ├── home_locators.py
│   ├── login_locators.py
│   └── product_locators.py
│
├── pages/
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── home_page.py
│   ├── login_page.py
│   └── product_page.py
│
├── tests/
│   ├── api/
│   │   ├── test_auth_api.py
│   │   ├── test_cart_api.py
│   │   ├── test_products_api.py
│   │   └── test_users_api.py
│   │
│   ├── integration/
│   │   ├── test_api_ui_cart.py
│   │   ├── test_api_ui_login.py
│   │   └── test_api_ui_products.py
│   │
│   └── ui/
│       ├── test_cart.py
│       ├── test_checkout.py
│       ├── test_e2e.py
│       ├── test_home.py
│       ├── test_login.py
│       └── test_products.py
│
├── utils/
│   ├── helpers.py
│   ├── logger.py
│   ├── random_data.py
│   └── waits.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── .github/
    └── workflows/
        └── tests.yml
```

## Test Coverage

The framework covers multiple testing layers:

- UI testing
- API testing
- UI/API integration testing
- End-to-end testing

### API Testing

API tests cover:

- Authentication
- Product retrieval
- Product creation
- Product update
- Product deletion
- Cart creation
- Cart retrieval
- Cart quantity updates
- Cart deletion
- Authorization and forbidden requests

### UI Testing

#### Authentication

- Successful login
- Invalid credentials
- Required email/password validation
- Logout

#### Home Page

- Product search
- Search with no results
- Product listing
- Product categories
- Product count

#### Product Page

- Product name
- Product price
- Product description
- Add product to cart
- Out-of-stock products
- Increase product quantity
- Decrease product quantity

#### Cart

- Added product verification
- Cart total calculation
- Product removal
- Removing all products
- Changing product quantity
- Checkout navigation

#### Checkout

- Billing address
- Bank Transfer
- Credit Card
- Cash on Delivery
- Buy Now Pay Later
- Gift Card
- Successful order completion

### UI/API Integration Testing

Integration tests verify that UI actions correctly affect backend API data.

Examples:

- Adding a product to the cart through UI and verifying it through API
- Changing cart quantity through UI and validating the API response
- Removing a product through UI and verifying its absence from the API cart
- Comparing product data returned by API with product data displayed in UI
- Updating a product through API and verifying the updated data in UI
- Verifying that API authentication credentials work in the UI

### End-to-End Scenarios

- Guest user adding a product to a cart
- Guest checkout restriction
- Complete purchase flow
- Search → Product → Cart → Checkout flow

## Page Object Model

The framework uses the **Page Object Model (POM)** to separate page interaction logic from test scenarios.

Page objects contain locators and reusable UI actions, while test files contain test scenarios and assertions.

### Example

```python
home = HomePage(page)
product = ProductPage(page)

home.open()
home.open_product("Hammer")
product.add_to_cart()
```

This keeps test cases readable and makes UI interaction logic easier to maintain.

## API Layer

API interactions are separated into dedicated API classes.

### Example

```python
products_api = ProductsApi()

response = products_api.get_products()

assert response.status_code == 200
```

This allows API functionality to be reused across API and integration tests.

## Running Tests Locally

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Playwright Chromium

```bash
playwright install chromium
```

### Run the complete test suite

```bash
pytest
```

### Run API tests

```bash
pytest tests/api
```

### Run UI tests

```bash
pytest tests/ui
```

### Run integration tests

```bash
pytest tests/integration
```

### Run a specific test file

```bash
pytest tests/ui/test_checkout.py
```

### Run a specific test

```bash
pytest tests/ui/test_checkout.py::test_credit_card
```

## Test Data and Environment

Environment-specific configuration is loaded through `python-dotenv`.

Create a local `.env` file:

```text
BASE_URL=https://practicesoftwaretesting.com
API_BASE_URL=https://api.practicesoftwaretesting.com
EMAIL=customer@practicesoftwaretesting.com
PASSWORD=welcome01
```

The `.env` file is excluded from Git using `.gitignore`.

## Allure Reports

The project uses `allure-pytest` for test reporting.

### Generate Allure results

```bash
pytest --alluredir=reports/allure-results
```

### Generate and open the report

```bash
allure serve reports/allure-results
```

## CI/CD

GitHub Actions is configured in:

```text
.github/workflows/tests.yml
```

The workflow prepares the Python and Playwright environment and runs automated tests on pushes and pull requests.

The target application is a public demo application, so some UI scenarios can be affected by application-side instability or timing issues, particularly in CI environments.

## Future Improvements

Planned improvements:

- API-based test data preparation
- Expanded API and integration coverage
- Improved Allure reporting
- Additional CI/CD checks
- Test execution markers for separating API, UI and integration suites
- Improved handling and isolation of unstable third-party/demo application behavior

## Author

**Dmytro Kavun**

QA Automation / Python / Playwright / Pytest

```

```
