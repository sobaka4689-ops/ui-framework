# Practice Software Testing — UI Automation Framework

UI automation framework for testing the Practice Software Testing demo application.

The project is built with **Python, Pytest and Playwright** and follows the **Page Object Model (POM)** approach.

## Tech Stack

- Python 3.12
- Pytest
- Playwright
- pytest-playwright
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
│   ├── integration/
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

## UI Test Coverage

The current UI test suite covers the following areas.

### Authentication

- Successful login
- Invalid credentials
- Required email/password validation
- Logout

### Home Page

- Product search
- Search with no results
- Product listing
- Product categories
- Product count

### Product Page

- Product name
- Product price
- Product description
- Add product to cart
- Out-of-stock products
- Increase product quantity
- Decrease product quantity

### Cart

- Added product verification
- Cart total calculation
- Product removal
- Removing all products
- Changing product quantity
- Checkout navigation

### Checkout

- Billing address
- Bank Transfer
- Credit Card
- Cash on Delivery
- Buy Now Pay Later
- Gift Card
- Successful order completion

### End-to-End Scenarios

- Guest user adding a product to a cart
- Guest checkout restriction
- Complete purchase flow
- Search → Product → Cart → Checkout flow

## Page Object Model

The framework uses the Page Object Model to separate page interaction logic from test scenarios.

### Example

```python
home = HomePage(page)
product = ProductPage(page)

home.open()
home.open_product("Hammer")
product.add_to_cart()
```

This keeps test cases readable and makes UI interaction logic easier to maintain.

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

### Run only UI tests

```bash
pytest tests/ui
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

The workflow prepares the Python and Playwright environment on pushes and pull requests.

UI tests are currently executed locally because the target application is a public demo application and its behavior can be less stable in CI environments.

## Future Improvements

Planned improvements:

- API test automation
- UI + API integration testing
- API-based test data preparation
- Expanded test coverage
- Improved Allure reporting
- Additional CI/CD checks
- API and UI test separation by execution markers

## Author

Dmytro Kavun

QA Automation / Python / Playwright / Pytest
