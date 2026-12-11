def out_the_door(msrp, make, model, electric):
    if make.lower() == "honda" and model.lower() == "accord":
        percent = 0.10
    elif make.lower() == "toyota" and model.lower() == "rav4":
        percent = 0.15
    elif electric == "Y":
        percent = 0.30
    else:
        percent = 0.05
    new_msrp = msrp - msrp * percent
    return new_msrp * 1.07

total_msrp = 0
total_price = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    make = input("Enter the make: ")
    model = input("Enter the model: ")
    electric = input("Is it electric? (Y/N): ").upper()
    msrp = float(input("Enter the MSRP: "))

    price = out_the_door(msrp, make, model, electric)
    total_msrp = total_msrp + msrp
    total_price = total_price + price

    print(f"Out the door price: ${price:,.2f}")

    response = input("Do you want to enter another car? (Yes/No): ")

print(f"Sum of all MSRPs: ${total_msrp:,.2f}")
print(f"Sum of all sales prices: ${total_price:,.2f}")
