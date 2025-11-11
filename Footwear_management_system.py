# Footwear Management System

print(" Welcome to Trendy Footwear Store ")

while True:
    print("\n------ Main Menu ------")
    print("1. Men")
    print("2. Women")
    print("3. Kids")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    total = 0 

    if choice == '1':
        print("\n Men's Footwear Collection:")
        print("1. Formal Shoes - ₹1200")
        print("2. Sports Shoes - ₹1500")
        print("3. Sandals - ₹800")
        men_choice = input("Choose your product (1-3): ")

        if men_choice == '1':
            total += 1200
        elif men_choice == '2':
            total += 1500
        elif men_choice == '3':
            total += 800
        else:
            print("Invalid option!")

    elif choice == '2':
        print("\n Women's Footwear Collection:")
        print("1. Heels - ₹1000")
        print("2. Flats - ₹700")
        print("3. Sneakers - ₹1300")
        women_choice = input("Choose your product (1-3): ")

        if women_choice == '1':
            total += 1000
        elif women_choice == '2':
            total += 700
        elif women_choice == '3':
            total += 1300
        else:
            print("Invalid option!")

    elif choice == '3':
        print("\n Kids' Footwear Collection:")
        print("1. School Shoes - ₹900")
        print("2. Flip-Flops - ₹400")
        print("3. Sports Shoes - ₹1000")
        kids_choice = input("Choose your product (1-3): ")

        if kids_choice == '1':
            total += 900
        elif kids_choice == '2':
            total += 400
        elif kids_choice == '3':
            total += 1000
        else:
            print("Invalid option!")

    elif choice == '4':
        print("\n Thank you for visiting Trendy Footwear Store! Visit again! ")
        break

    else:
        print("Please choose a valid option!")
        continue

    # Show bill
    print(f"\nYour total amount is: ₹{total}")

    # Apply discount
    if total > 1000:
        discount = total * 0.10
        total -= discount
        print(f" Congratulations! You got a 10% discount of ₹{discount}")
        print(f"Your discounted total is: ₹{total}")

    # Payment
    print("\nSelect Payment Method:")
    print("1. Cash")
    print("2. UPI")
    print("3. Card")
    payment = input("Enter payment option (1-3): ")

    if payment in ['1', '2', '3']:
        print("\nPayment Successful!")
    else:
        print("\n Invalid Payment Option, transaction cancelled.")

    print("\n Thank you for shopping with us! Visit again! ")
    break
    
