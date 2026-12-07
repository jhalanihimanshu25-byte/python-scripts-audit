
def calculate_final_price(price):
    discount = price * 0.15
    discounted_price = price - discount

    gst = discounted_price * 0.18
    final_price = discounted_price + gst

    print(f"Original Price: ₹{price:.2f}")
    print(f"Discount (15%): ₹{discount:.2f}")
    print(f"Price After Discount: ₹{discounted_price:.2f}")
    print(f"GST (18%): ₹{gst:.2f}")
    print(f"Final Price: ₹{final_price:.2f}")


price = float(input("Enter the original price: ₹"))
calculate_final_price(price)
