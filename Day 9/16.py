# def factorial (n) :

#     if n == 0 :
#         return 1
    
#     elif n == 1 :
#         return 1

#     else :
#         return  n * factorial(n-1)


# def main() :

#     n = int(input("Enter your value :"))
#     result = factorial (n)
#     print(f"The factorial of {n} is {result}")

# main()


# def fibo (n) :

#     if n == 0 :
#         return 0
    
#     elif n == 1 :
#         return 1
    
#     else :
#         return fibo(n -1) + fibo(n-2)
    

# def main() :

#         n = int(input("Enter your value :"))
#         result = fibo (n)
#         print(f"The fibo of {n} is {result}")

# main()



arr = [1,2,3,4,5,6,7,8,9,10]
element = 12

def linearsearch(arr , element) :

    for i in range(len(arr)) :
        if arr[i] == element :
         return i
         return  -1
    
result = linearsearch(arr, element)
print(f"The element of {element} is index {result}")


















