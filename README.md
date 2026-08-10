# Practice Software Testing — Test Automation Framework

Test automation framework for testing the [Practice Software Testing](https://practicesoftwaretesting.com/) demo application.

The project is built with **Python, Pytest, Playwright and Requests** and follows the **Page Object Model (POM)** approach for UI automation.

The framework includes:

- UI tests
- API tests
- UI/API integration tests
- End-to-end scenarios
- HTML test reporting
- Allure reporting

## Tech Stack

- Python 3.12+
- Pytest
- Playwright
- pytest-playwright
- Requests
- Allure
- pytest-html
- Faker
- python-dotenv
- GitHub

## Project Structure

```text
ui_framework/
│
├── api/
│   ├── auth_api.py
│   ├── cart_api.py
│   ├── products_api.py
│   ├── users_api.py
│   └── invoice_api.py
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
├── docs/
│   ├── TEST_CASES.md
│   └── TEST_EXECUTION.md
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── .github/
    └── workflows/
        └── tests.yml
```

## Test Coverage

The framework covers multiple testing layers.

### API Testing

API tests cover:

- Authentication
- Product retrieval
- Product creation
- Product update
- Product deletion and authorization
- Cart creation
- Cart retrieval
- Cart quantity updates
- Cart deletion
- User authorization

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
- Product names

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
- Updating cart data through UI and validating the API state
- Comparing product data returned by API with product data displayed in UI
- Updating a product through API and verifying the updated data in UI
- Verifying API authentication credentials through the UI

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

## Test Reporting

### HTML Report

The project uses `pytest-html` to generate self-contained HTML reports.

Generate a report:

```bash
pytest --html=reports/report.html --self-contained-html
```

The report is generated locally at:

```text
reports/report.html
```

The `reports/` directory is excluded from Git because reports are generated execution artifacts.

### Allure Report

The project also supports Allure reporting.

Generate Allure results:

```bash
pytest --alluredir=reports/allure-results
```

Open the report:

```bash
allure serve reports/allure-results
```

## Test Execution

The complete test suite was executed locally.

Example execution result:

```text
55 tests collected
51 passed
3 failed
1 error
```

The detailed test cases and execution results are available in:

- [Test Cases](docs/TEST_CASES.md)
- [Test Execution Report](docs/TEST_EXECUTION.md)

The target application is a public demo environment. Some UI scenarios can be affected by application-side instability, shared demo data, authentication/session state and timing issues.

For this reason, failed tests should be re-run to distinguish environment-related failures from actual automation defects.

## CI/CD

The project includes a GitHub Actions workflow configuration.

However, automated CI execution is currently not used as the primary test execution method because the target public demo application's environment does not provide reliable execution in the GitHub Actions environment.

Tests are therefore executed locally.

## Future Improvements

Possible future improvements include:

- API-based test data preparation
- Expanded API and integration coverage
- Additional negative API scenarios
- Test execution markers
- Improved test data isolation
- Improved reporting
- Additional reusable fixtures
- More robust handling of unstable demo-environment behavior

## Author

**Dmytro Kavun**

QA Automation / Python / Playwright / Pytest
