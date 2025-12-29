import math


def machine():
    i = 0
    while True:

        try:
            if i == 0:
                num1 = float(input("Enter first number :"))
                oper = input("Choose operator (+,*,/,^,-,log)")
                num2 = float(input("Enter secomd number :"))
                if oper == "+":
                    result = num1 + num2
                elif oper == "-":
                    result = num1 - num2
                elif oper == "*":
                    result = num1 * num2
                elif oper == "/":
                    result = num1 / num2
                elif oper == "^":
                    result = math.pow(num1, num2)
                elif oper == "log":
                    result = math.log(num2, num1)
                else:
                    print("Please Enter valid operator")
                    continue
                print(f"The result is :{result}")
                i += 1
            else:
                oper = input("Choose operator (+,*,/,-.^.log)")
                num3 = float(input("Enter next number"))
                if oper == "+":
                    result = result + num3
                elif oper == "-":
                    result = result - num3
                elif oper == "*":
                    result = result * num3
                elif oper == "/":
                    result = result / num3
                elif oper == "^":
                    result = math.pow(result, num3)
                elif oper == "log":
                    result = math.log(num3, result)
                else:
                    print("Please Enter valid operator")
                    continue
                print(f"The result is : {result}")
        except ValueError:
            print("Please Enter number")
            continue
        except ZeroDivisionError:
            print("Cannot divde by zero")
            continue
        except KeyboardInterrupt:
            print("\n Exiting the calculator, Goodbye!")
            break

        except Exception as e:
            print(f"An error: {e}")


def main():
    print(" -----  Welcome to the Calculator -----")
    machine()
    print("--- Thank you for using the calculator ---")


if __name__ == "__main__":
    main()
