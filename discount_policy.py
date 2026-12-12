
class DiscountPolicy:

    def get_discount(self, customer_type):

        # Premium customers receive a 20% discount.
        if customer_type == "premium":
            return 20

        # Regular customers receive a 5% discount.
        if customer_type == "regular":
            return 5

        # Unknown customers receive no discount.
        return 0
