from random import choice


def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b 

def div(a, b):
    return a / b if b != 0 else "Can't devide by 0"

while True: 
    print("\n=== Calculator ===")
    print("1. + \n2. - \n3. x \n4. / \n5. End")
    choice = input("Choose Operation: ")

    if choice == "5":
        print("Thank you for using the calculator!")
        break
    
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid input! Please choose 1, 2, 3, 4, or 5.")
        continue
    
    a = float(input("Input First Number: "))
    b = float(input("Input Second Number: "))

    if choice == "1":
        print("Result:", add(a, b))
    elif choice == "2":
        print("Result:", sub(a, b))
    elif choice == "3":
        print("Result:", mul(a, b))
    elif choice == "4":
        print("Result:", div(a, b))