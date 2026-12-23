# Name: Vicky Sao
# Roll No: RU-25-10713
# Unit: 1
# Question: 1.1

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Not a Prime Number")
        else:
            prime = True
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            if prime:
                print("Prime Number")
            else:
                print("Not a Prime Number")

        print("Prime Factors:")
        for i in range(2, n + 1):
            while n % i == 0:
                print(i, end=" ")
                n = n // i
        print()

    elif choice == 2:
        n = int(input("Enter a number: "))
        temp = n
        rev = 0
        arm = 0
        digits = len(str(n))

        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            arm += digit ** digits
            temp //= 10

        if rev == n:
            print("Palindrome Number")
        else:
            print("Not Palindrome")

        if arm == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while b != 0:
            a, b = b, a % b

        gcd = a
        lcm = abs(x * y) // gcd if gcd != 0 else 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program Exited")
        break

    else:
        print("Invalid Choice! Try Again")
        continue