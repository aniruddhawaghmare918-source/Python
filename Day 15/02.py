while True:
    a = int(input("Enter Your Number: "))

    try:
        if a / 0:
            print("Done!")
            
    except Exception as e:
        print(e)