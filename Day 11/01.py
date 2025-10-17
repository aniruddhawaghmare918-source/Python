with open("sample.txt", "r") as f:
    data = f.read()
    print(data)




# with open("sample1.txt", "r") as f :
#     data =f.read()
#     print(data)



for i in range (0,6) :
    f = open(f"Data/Sample3{i}._txt","w")
    f.write(f"good night{i}")
    f.close()
