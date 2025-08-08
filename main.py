print("===== Sign Up =====")
name = input("Enter Your Name: ")
email = input("Enter Your Email: ")
password = input("Enter Your Password: ")

print("\n===== Login =====")
emailLogin = input("Enter Your Email Login: ")
passwordLogin = input("Enter Your Password Login: ")

if email == emailLogin and password == passwordLogin:
    print("\nWelcome to Discount System")

    # Input Section
    personName = name
    storeName = input("Enter Store Name: ")
    bike = input("Bike pe gaye ya nahi? (yes/no): ")
    productCount = int(input("How any product did the customer buy?: "))
    # step 1:total price ko start mai 0 set karty hai
    totalPrice = 0
    # step 2:Loop chalte hai jitni bhi product user ne buy ki hai
    for i in range(productCount):
        price = float(input(f"Enter price of product {i+1}: "))
        totalPrice += price

    # Discount Calculation
    if totalPrice <= 15000:
        discount = 25
    elif totalPrice <= 25000:
        discount = 35
    elif totalPrice <= 50000:
        discount = 75
    elif totalPrice == 78000:
        discount = 78
    elif totalPrice > 78000:
        discount = 85
    else:
        discount = 0

    discountAmount = totalPrice * discount / 100
    finalPrice = totalPrice - discountAmount

    # Output Section
    print("\n===== BILL SUMMARY =====")
    print("Customer Name:", personName)
    print("Store Name:", storeName)
    print("Bike Used:", bike)
    print("Total Products:", productCount)
    print("Total Price:", totalPrice)
    print("Applied Discount:", discount, "%")
    print("Discount Amount:", discountAmount)
    print("Final Payable Amount:", finalPrice)

else:
    print("Incorrect Email or Password. Access Denied.")
