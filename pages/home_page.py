from playwright.sync_api import Page, expect

class HomePage:

    def __init__(self, page: Page):
        self.page = page

        self.sort_button = page.locator(".product_sort_container")

        self.cart_button = page.locator('[data-test="shopping-cart-link"]')


    def is_sort_button_visible(self):
        expect(self.sort_button).to_be_visible()

    def is_cart_button_visible(self):
        expect(self.cart_button).to_be_visible()

    def sort_price_low_to_high(self):
        self.sort_button.select_option(label="Price (low to high)")
    
    #to verify the items are sorted by price low to high    
    def verify_price_low_to_high(self):

        prices = self.page.locator(".inventory_item_price").all_text_contents()

        price_list = [float(price.replace("$", "")) for price in prices]

        assert price_list == sorted(price_list)
        
        #add to cart or remove from cart based on the item name

    def add_or_remove_item_from_cart(self, item_name: str):

        item_locator = self.page.locator(".inventory_item").filter(
            has_text=item_name
        )

        add_button = item_locator.get_by_role("button", name="Add to cart")

        remove_button = item_locator.get_by_role("button", name="Remove")

        if add_button.is_visible():
         add_button.click()
        else:
         remove_button.click()
         
       
        cart_button = self.page.locator('[data-test="shopping-cart-link"]').click()
        checkout=self.page.get_by_role("button",name="Checkout").click()
        
        first_name=self.page.get_by_placeholder("First Name").fill("Raj")
        last_name=self.page.get_by_placeholder("Last Name").fill("Doddamani")
        zip_code=self.page.get_by_placeholder("Zip/Postal Code").fill("411057")
        
        self.page.locator("#continue").click()
        self.page.locator("#finish").click()
        