import re
email=input("enter mail:")
pattern=r'^[a-za-z0-9._%+-]+@[a-za-z0-9._]+\.[a-za-z]{2,}$'
if re.match(pattern,email):
    print("valid email address")
else:
    print("invalid email address")
