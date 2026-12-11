def wall_area(length, width, height):
    return 2 * length * height + 2 * width * height

def flat_area(length, width):
    return length * width

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    length = float(input("Enter the length of the room: "))
    width = float(input("Enter the width of the room: "))
    height = float(input("Enter the height of the room: "))

    walls = wall_area(length, width, height)
    wall_gallons = walls / 50

    ceiling = flat_area(length, width)
    ceiling_gallons = ceiling / 50

    print(f"Wall square footage: {walls:,.2f}")
    print(f"Gallons of wall paint: {wall_gallons:.2f}")
    print(f"Gallons of ceiling paint: {ceiling_gallons:.2f}")

    response = input("Do you want to enter another room? (Yes/No): ")
