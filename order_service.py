
from discount_policy import DiscountPolicy
from pricing_service import PricingService


class OrderService:

    def __init__(self):

        # Initialize pricing and discount services.
        self.discount_policy = DiscountPolicy()

        self.pricing_service = PricingService()

    def create_order(
        self,
        price,
        customer_type
    ):

        # Retrieve the customer discount.
        discount = (
            self.discount_policy.get_discount(
                customer_type
            )
        )

        # Calculate the payable amount.
        final_price = (
            self.pricing_service.calculate_final_price(
                price,
                discount
            )
        )

        # Return the order information.
        return {
            "original_price": price,
            "customer_type": customer_type,
            "final_price": final_price
        }
