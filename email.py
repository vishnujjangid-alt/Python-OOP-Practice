email = input("Enter Email:")
domain = email.split('@')[-1]


if '@' in email and "." in domain :
    print("vaild Email :",email)
    
else :
    print("Invaild Email")