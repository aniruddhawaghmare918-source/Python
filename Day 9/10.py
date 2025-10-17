# '''

#     5! = 5 X 4 X 3 X 2 X 1 = 120

#     factorial
#         0 -> 1
#         1 -> 1

#     Fourmula -> n * factorial(n - 1)
# '''

def factorial(n):
    if n == 0:
        return 1
    
    elif n == 1:
        return 1
    
    else:
        return n * factorial(n - 1)
    

def main():
    n = int(input("Enter Your Value: "))
    result = factorial(n)
    print(f"The Factorial of {n} is = {result}")

main()