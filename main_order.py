
from order_service import OrderService


def main():

    # Initialize the order processing service.
    service = OrderService()

    # Create an order for a premium customer.
    order = service.create_order(
        price=1000,
        customer_type="premium"
    )

    # Display the resulting order.
    print(order)


if __name__ == "__main__":
    main()
