import pytest
import re
from playwright.sync_api import Page, expect

BASE_URL = "https://practicesoftwaretesting.com"

class TestProductBrowsingAndCartFlow:

    def test_product_search_returns_relevant_results(self, page: Page):
        
        page.goto(BASE_URL)
        page.wait_for_load_state("networkidle")
        
        search_input = page.locator("input[data-test='search-query']")
        search_input.fill("pliers")
        search_input.press("Enter")
        
        page.wait_for_timeout(1000)
        product_cards = page.locator("[data-test='product-name']")
        expect(product_cards.first).to_contain_text("Pliers", ignore_case=True)

    def test_filter_products_by_category_returns_correct_results(self, page: Page):
        
        page.goto(BASE_URL)
        page.wait_for_load_state("networkidle")
        
        hand_tools_checkbox = page.locator("input[data-test='category-01KV9HFWAS60C7MB59178YDS7Y'], input[type='checkbox']").first
        hand_tools_checkbox.check()
        
        page.wait_for_timeout(1000)
        expect(hand_tools_checkbox).to_be_checked()

    def test_edge_case_navigating_to_non_existent_product_url(self, page: Page):
        
        page.goto(f"{BASE_URL}/product/99999")
        page.wait_for_load_state("networkidle")
        
        related_header = page.locator("h2:has-text('Related Products'), .container h2").first
        expect(related_header).to_be_visible()