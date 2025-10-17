s1 = int(input("Enter your marks :"))
s2 = int(input("Enter your marks :"))
s3 = int(input("Enter your marks :"))


avg = (s1 + s2 + s3) / 3
print(f"the AVG ={avg}")
print("\n")


if s1> 35 and s2> 35 and s3> 35:
    print("you are pass")

else:
    print("you are fail due to less marks")