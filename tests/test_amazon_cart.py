from pages.home_page import HomePage
from data.home_page_data import HomePageData

def test_amazon(browser):
    home_page = HomePage(browser)
    home_page.navigate_to_home_page()
    home_page.search_item(HomePageData.search_item)
    home_page.search_item_display(HomePageData.search_item)
    home_page.adding_search_item_to_cart(HomePageData.search_item)

