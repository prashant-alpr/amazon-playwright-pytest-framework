from playwright.sync_api import expect
from locators.home_page_locator import HomePageLocators
from locators.cart_page_locator import CartPageLocators
from data.cart_page_data import CartPageData

class HomePage:
    def __init__(self, page):
        self.page = page

    def navigate_to_home_page(self):
        """ Navigate to Amazon Home Page. """
        self.page.goto(url="https://amazon.in", wait_until="domcontentloaded")
        continue_shopping = self.page.get_by_role("button", name=HomePageLocators.continue_shopping)
        if continue_shopping.is_visible():
            continue_shopping.click()

    def search_item(self, item):
        """ Search for an item. """
        self.page.get_by_placeholder(HomePageLocators.search_box).fill(item)
        self.page.locator(HomePageLocators.search_button).click()

    def search_item_display(self, item):
        """ Verify search item is displayed. """
        expect(self.page.get_by_text(item).first).to_be_visible()

    def adding_search_item_to_cart(self, item):
        """ Adding search item to the chart. """
        with self.page.expect_popup() as page1_info:
            self.page.locator(f"{HomePageLocators.search_item_result}'{item}']").first.click()
        page1 = page1_info.value
        expect(page1.locator(HomePageLocators.product_title)).to_contain_text(item)
        page1.locator(HomePageLocators.add_to_cart_button).click()
        expect(page1.locator(
            f"{CartPageLocators.product_image}'{item}')]")).to_be_visible()
        expect(page1.locator(CartPageLocators.added_to_cart_msg)).to_contain_text(CartPageData.added_to_cart_msg)
        page1.locator(CartPageLocators.go_to_cart).click()
        expect(page1.locator(CartPageLocators.cart_pg_product)).to_contain_text(item)
        expect(page1.locator(CartPageLocators.cart_pg_product_quantity)).to_have_text(CartPageData.default_quantity)



