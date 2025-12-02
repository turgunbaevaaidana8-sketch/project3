seats = {}

for num in range(1, 21):
    if num in [1, 2, 3, 4]:
        seat_type = "first"
    elif num in [9, 10, 11, 12]:
        seat_type = "emergency"
    else:
        seat_type = "regular"

    seats[num] = {
        "type": seat_type,
        "status": "available"
    }

FIRST_CLASS_FEE = 200.0
total_fees = 0.0
purchased = []

def show_seats():
    print("\nCurrent Seats:")
    print("-------------------------------------------")
    for num in range(1, 21):
        print("Seat", num, "- Type:", seats[num]["type"], "- Status:", seats[num]["status"])
    print()

print("Seats 1–4 = First Class ($200 fee)")
print("Seats 9–12 = Emergency Row")
print("All others = Regular seats\n")

while True:
    show_seats()
    print("Menu:")
    print("1 - Purchase seats")
    print("2 - Exit")
    choice = input("Choose 1 or 2: ")

    if choice == "2":
        break
    if choice != "1":
        print("Invalid choice.\n")
        continue

    amount = int(input("How many seats would you like to buy? "))
    if amount < 1:
        print("You must buy at least one seat.\n")
        continue

    for i in range(amount):
        while True:
            seat_num = int(input("Choose seat number (1–20): "))

            if seat_num < 1 or seat_num > 20:
                print("This kind of seat does not exist.\n")
                continue

            if seats[seat_num]["status"] == "taken":
                print("That seat is already taken.\n")
                continue

            seat_type = seats[seat_num]["type"]

            if seat_type == "emergency":
                print("You selected an EMERGENCY ROW seat.")
                print("You must agree to help in an emergency situation on the plane.")
                confirm = input("Do you accept? (yes or no): ")
                if confirm != "yes":
                    print("You did not accept responsibility.\n")
                    continue

            if seat_type == "first":
                print("You selected a FIRST CLASS seat.")
                print("Extra fee is: $200")
                confirm = input("Continue? (yes or no): ")
                if confirm != "yes":
                    print("Seat cancelled.\n")
                    continue
                else:
                    total_fees =total_fees + FIRST_CLASS_FEE

            seats[seat_num]["status"] = "taken"
            purchased.append(seat_num)
            print("Seat", seat_num, "has been successfully purchased!\n")
            break



print("\nThank you!")

if purchased:
    print("Purchased seats:", purchased)
else:
    print("No seats purchased.")
print("Total first class fees: $", total_fees)