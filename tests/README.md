# QA Automation Assignment - Practice Software Testing

This repository contains Playwright automated tests for the Practice Software Testing website. It covers product browsing features and an end-to-end user registration and login flow using Python and pytest.

## Project Structure

 `tests/test_user_flow.py` - Contains the registration and login flows.
 `tests/test_product_flow.py` - Contains product catalog interactions (searching and filtering).
 `requirements.txt` - Lists the Python packages required to run the tests.

## Local Setup

Make sure you have Python 3.10 or higher installed on your system.

1. Clone the project repository:
git clone https://github.com/haf-sy/qa-automation-assignment.git
cd qa-automation-assignment
Set up and activate a Python virtual environment:


python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
Install the required dependencies and browser binaries:


pip install -r requirements.txt
python -m playwright install
Running the Tests
You can run the full test suite in either headed or headless mode.

Run in Headed Mode (with visible browser UI)

python -m pytest --browser chromium --headed
Run in Headless Mode (background execution)

python -m pytest --browser chromium
Run a Specific Test File
If you only want to run the user flow authentication tests:


python -m pytest tests/test_user_flow.py --headed

Automated Test Cases
1. User Authentication Flow (test_user_flow.py)
TC01 (User Registration): Navigates to the sign-up page, fills out the user profile form with a dynamically generated email to prevent data collision, and verifies successful redirection back to the login page.

TC03 (Form Validation): Submits invalid formatting (bad email and short password) to ensure the system catches the errors on the front end and halts submission.

TC04 (User Login): Takes the unique credentials created in TC01 and logs into the application, confirming the user lands securely on the main account view.

2. Catalog & Product Flow (test_product_flow.py)
TC02 (Search Functionality): Queries the keyword "pliers" in the main search input field and confirms the resulting product cards match the term.

TC07 (Category Filters): Verifies checking a high-level tool category updates the active filter status components.

TC09 (404 Fallback): Directs the browser to a non-existent item path to check if the interface gracefully shows standard related product recommendations instead of crashing.