def next_month_sales(month, sales):
    month = month.lower()[:3]
    if month in ("jan", "feb", "mar"):
        percent = 0.10
    elif month in ("apr", "may", "jun"):
        percent = 0.15
    elif month in ("jul", "aug", "sep"):
        percent = 0.20
    else:
        percent = 0.25
    return sales * (1 + percent)

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    last_name = input("Enter your last name: ")
    month = input("Enter the month (Jan, Feb, ...): ")
    sales = float(input("Enter the sales: "))

    forecast = next_month_sales(month, sales)

    print(f"Last name: {last_name}")
    print(f"Next month's sales: ${forecast:,.2f}")

    response = input("Do you want to enter another one? (Yes/No): ")
