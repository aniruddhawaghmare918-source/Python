def addfournum(a, b, c, d) :
    return (a+b+c+d)/4

def main():
    a = int(input("Enter your value"))
    b = int(input("Enter your value"))
    c = int(input("Enter your value"))
    d = int(input("Enter your value"))

    result = addfournum(a,b,c,d)
    print(f"The Avg ={result}")

main()