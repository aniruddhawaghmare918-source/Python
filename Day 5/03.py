s1 = int(input("Enter your marks"))
s2 = int(input("Enter your marks"))
s3 = int(input("Enter your marks"))

avg = (s1 + s2 + s3) /3
print(f"THE AVG = {avg}")
print("\n")

if s1 >35 and s2 >35 and s3 >35 :
    if avg > 50:
        print("You are pass" )

    else:
        print("fail due to less avg")

else : 
    print("you are fail" )