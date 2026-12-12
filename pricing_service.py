
class PricingService:

    def calculate_final_price(
        self,
        price,
        discount
    ):

        # Apply the supplied discount.
        discount_amount = price * discount

        # Return the final amount.
        return price - discount_amount
