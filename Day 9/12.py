def factorial (n) :

    if n == 0 :
        return 1
    
    elif n == 1 :
        return 1
    
    else :  

        return n * factorial (n-1)

    
def main() :
    n = int(input("Enter your value : "))
    result = factorial (n)
    print(f"The factorial of {n} is {result}")

main()