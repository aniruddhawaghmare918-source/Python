def Auth(password):

    if password == "1234":
        print("Login To System")
    else:
        print("Invalid Details")


def main():
    password = input("Enter Your Password: ")
    Auth(password)

main()