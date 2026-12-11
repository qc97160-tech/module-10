def ticket_price(miles):
    if miles >= 30:
        return 12
    elif miles >= 20:
        return 10
    elif miles >= 10:
        return 8
    else:
        return 5

total = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter your last name: ")
    miles = float(input("Enter the miles from downtown Chicago: "))

    price = ticket_price(miles)
    total = total + price

    print(f"Last name: {last_name}")
    print(f"Ticket price: ${price:.2f}")

    response = input("Do you want to enter another ticket? (Yes/No): ")

print(f"Total of all tickets: ${total:.2f}")
