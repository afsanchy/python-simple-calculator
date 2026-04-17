def add(a, b):
    return a+b

def sub(a, b):
    return a-b

def mul(a, b):
    return a*b

def div(a, b):
    if(b==0):
        return "Error! Cannot divide by Zero"
    else:
        return a/b
    
def get_input():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        return a, b
    except ValueError:
        print("Invalid number input")
        return None, None
    
def main():
    while True:
        print("\n----Simple Calculator----")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. exit")
        
        choice = (input("Enter your choice: "))

        if choice == "1":
            a, b = get_input()
            if a is None:
                continue
            print("Result: ", add(a,b))

        elif choice == "2":
            a, b = get_input()
            if a is None:
                continue
            print("Result: ", sub(a,b))
        
        elif choice == "3":
            a, b = get_input()
            if a is None:
                continue
            print("Result: ", mul(a, b))

        elif choice == "4":
            a, b = get_input()
            if a is None:
                continue
            print("Result: ", div(a, b))
        elif choice == "5":
            print("Goodbye")
            break



main()