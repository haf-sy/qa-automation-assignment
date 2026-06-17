import pytest
import time
import re
from playwright.sync_api import Page, expect

BASE_URL = "https://practicesoftwaretesting.com"


@pytest.fixture(scope="module")
def user_credentials():
    unique_timestamp = int(time.time())
    return {
        "email": f"qa_test_{unique_timestamp}@example.com",
        "password": f"XyZ9!_kP{unique_timestamp}" 
    }

def test_successful_user_registration(page: Page, user_credentials):
    
    page.goto(f"{BASE_URL}/auth/login")
    page.wait_for_load_state("networkidle")
    
   
    page.locator("a:has-text('Register your account')").click()
    page.wait_for_url(re.compile(r".*/auth/register"))
    page.wait_for_load_state("networkidle")
    
    
    page.get_by_placeholder("First name *").fill("Hafsa")
    page.get_by_placeholder("Your last name *").fill("Iddris")
    page.locator("#dob").fill("1998-05-15")
    
    
    page.locator("#country").select_option(label="Germany") 
    page.wait_for_timeout(1500) 

    page.get_by_placeholder("Your Postcode *").fill("95028")
    page.get_by_placeholder("e.g. 42 *").fill("12")
    page.get_by_placeholder("Your Street *").fill("Hauptstrasse")
    page.get_by_placeholder("Your City *").fill("Hof")
    page.get_by_placeholder("Your State *").fill("Bayern")
    
    
    page.get_by_placeholder("Your phone *").fill("01512345678")
    page.locator("#email").fill(user_credentials["email"])
    page.locator("#password").fill(user_credentials["password"])
    

    page.locator("button:has-text('Register'), button[type='submit']").first.click()
    
    
    page.wait_for_url(re.compile(r".*/auth/login"), timeout=20000)
    expect(page).to_have_url(re.compile(r".*/auth/login"))


def test_registration_failure_missing_password(page: Page):
    
    page.goto(f"{BASE_URL}/auth/register")
    page.wait_for_load_state("networkidle")
    
    page.get_by_placeholder("First name *").fill("Hafsa")
    page.get_by_placeholder("Your last name *").fill("Iddris")
    page.locator("#dob").fill("1998-05-15")
    
    page.locator("#country").select_option(label="Germany")
    page.wait_for_timeout(1000)
    
    page.get_by_placeholder("Your Postcode *").fill("95028")
    page.get_by_placeholder("e.g. 42 *").fill("12")
    page.get_by_placeholder("Your Street *").fill("Hauptstrasse")
    page.get_by_placeholder("Your City *").fill("Hof")
    page.get_by_placeholder("Your State *").fill("Bayern")
    
    page.get_by_placeholder("Your phone *").fill("01512345678")
    page.locator("#email").fill(f"error_test_{int(time.time())}@example.com")
    
    
    page.locator("button:has-text('Register'), button[type='submit']").first.click()
    
    expect(page).to_have_url(re.compile(r".*/auth/register"))


def test_successful_user_login(page: Page, user_credentials):
    
    page.goto(f"{BASE_URL}/auth/login")
    page.wait_for_load_state("networkidle")
    
   
    page.locator("#email").fill(user_credentials["email"])
    page.locator("#password").fill(user_credentials["password"])
    
    page.locator("button[type='submit'], .btnSubmit").first.click()
    
    
    page.wait_for_url(re.compile(r".*/account"), timeout=15000)
    expect(page).to_have_url(re.compile(r".*/account"))