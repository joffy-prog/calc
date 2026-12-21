name = input("Enter your name: ")
age = input("Enter your age: ")
is_student = True if input("Are you a student? (Y/N): ").strip().lower() == "y" else False

while True:
    if age.isdigit() and int(age) < 18:
        print(f"Hello {name}, you are {age} years old and a minor, NOT AUTHORIZED.")
        break
    elif not is_student:
        print(f"Hello {name}, you are {age} years old and not a student, NOT AUTHORIZED.")
        break
    else:
        print(f"Hello {name}, you are {age} years old and a student, AUTHORIZED.")
        break
    
    
authentication_code =1234
reg_no = input("Enter your registration number: ").strip().upper()



while True:
    authentication = input("Enter your authentication code: ")
    
    if not authentication  == str(authentication_code):
        print("Authentication Failed.Please Try Again.")
        continue
        
    else:
        print("Authentication Successful.")
        break
while True:
    select_action = input("Select an action (1. View Profile, 2. Update Profile, 3. Logout): ").strip()

    if select_action == "1":
       print(f"VIEWING PROFILE: Name: {name}, Age: {age}, Student: {is_student}, Registration Number: {reg_no}")
       break

    elif select_action == "2":
        new_name = input("Enter your new name: ")
        new_age = input("Enter your new age: ")
        is_student = True if input("Are you a student (Y/N): ").strip().lower() == "y" else False
        print(f"Profile Updated: Name: {new_name}, Age: {new_age}, Student: {is_student}, Registration Number: {reg_no}")
    
        name = new_name
        age = new_age
        break
    else:
        print("SUCCESSFULLY LOGGED OUT.")
        break

