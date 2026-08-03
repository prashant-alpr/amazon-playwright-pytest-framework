
class CartPageLocators:
    """ Cart Page Locators """

    product_image = "//div[@id='add-to-cart-confirmation-image']/div/a/img[contains(@alt,"
    added_to_cart_msg = "//div[@id='NATC_SMART_WAGON_CONF_MSG_SUCCESS']"
    go_to_cart = "//span[@id='sw-gtc']/span/a"
    cart_pg_product = "//span[@class='a-truncate-cut']"
    cart_pg_product_quantity = "//span[@data-a-selector='inner-value']"