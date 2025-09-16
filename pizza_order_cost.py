def calculate_order_cost():
    """
    Calculates the total cost of a pizza order based on size, toppings, and delivery distance.
    """
    try:
        # Prompt the user for order details
        pizza_size = input("Enter pizza size (small/large): ").lower()
        num_toppings = int(input("Enter the number of additional toppings: "))
        delivery_distance = int(input("Enter delivery distance in miles: "))

        total_cost = 0

        # Calculate pizza base price
        if pizza_size == "small":
            total_cost += 8
        elif pizza_size == "large":
            total_cost += 12
        else:
            print("Invalid pizza size. Please choose 'small' or 'large'.")
            return

        # Calculate topping cost
        total_cost += num_toppings * 1

        # Calculate delivery fee
        if delivery_distance <= 5:
            total_cost += 2
        else:
            total_cost += 2 + (delivery_distance - 5) * 1

        print(f"\nYour total order cost is: ${total_cost:.2f}")

    except ValueError:
        print("Invalid input. Please enter a number for toppings and distance.")

if __name__ == "__main__":
    calculate_order_cost()