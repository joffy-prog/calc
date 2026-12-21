email1 = input("Enter your email: ")
password1 = input("Enter your password:")

print(len(email1))
print(len(password1))

email = email1.strip()
password = password1.strip()

print(len(email1) == len(email))
print(len(password1) == len(password))

if not email.endswith(".com"):
    print("Email must end with .com")
elif password == email:
    print("Password must not be the same as email")

elif "@" not in email:
    print("Your email donot have @")

# elif email != email[0].isalnum() and email != email[-1].isalnum():
# print("Invalid email! Email must start and end with a letter or number")
else:
    print("Yes")
