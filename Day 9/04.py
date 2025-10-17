def Auth(password) :

    if password == "1234" :
        print("Login to system")
    else :
        print ("Invalid password")


def main () :
    password = input("Enter your password :")
    Auth(password)

main()