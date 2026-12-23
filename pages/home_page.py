from playwright.sync_api import Page, expect


class HomePage:

    def __init__(self, page: Page):
        self.page = page

        self.sort_button = page.locator(".product_sort_container")

        self.cart_button = page.locator(
            '[data-test="shopping-cart-link"]'
        )

    # Verify sort button
    def is_sort_button_visible(self):
        expect(self.sort_button).to_be_visible()

    # Verify cart button
    def is_cart_button_visible(self):
        expect(self.cart_button).to_be_visible()

    # Sort products by price
    def sort_price_low_to_high(self):
        self.sort_button.select_option(
            label="Price (low to high)"
        )

    # Verify product prices
    def verify_price_low_to_high(self):

        prices = self.page.locator(
            ".inventory_item_price"
        ).all_text_contents()

        price_list = [
            float(price.replace("$", ""))
            for price in prices
        ]

        assert price_list == sorted(price_list)

    # Add or remove a product
    def add_or_remove_item_from_cart(self, item_name: str):

        item_locator = self.page.locator(
            ".inventory_item"
        ).filter(has_text=item_name)

        expect(item_locator).to_have_count(1)

        add_button = item_locator.get_by_role(
            "button", name="Add to cart"
        )

        remove_button = item_locator.get_by_role(
            "button", name="Remove"
        )

        if add_button.is_visible():
            add_button.click()

        elif remove_button.is_visible():
            remove_button.click()

        else:
            raise AssertionError(
                f"Cart button not found for {item_name}"
            )

    # Open shopping cart
    def open_cart(self):
        self.cart_button.click()

    # Complete checkout
    def checkout(self):

        self.page.get_by_role(
            "button", name="Checkout"
        ).click()

        self.page.get_by_placeholder(
            "First Name"
        ).fill("Raj")

        self.page.get_by_placeholder(
            "Last Name"
        ).fill("Doddamani")

        self.page.get_by_placeholder(
            "Zip/Postal Code"
        ).fill("411057")

        self.page.locator("#continue").click()

        self.page.locator("#finish").click()

        expect(
            self.page.locator(".complete-header")
        ).to_have_text("Thank you for your order!")
