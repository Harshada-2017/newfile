age=15
try:
    if age<18:
        raise ValueError("Not eligilbe")
except ValueError as e:
    print("no access,",e)

else:
    print("access granted")
    
sage = 15

if sage < 18:
    
    raise ValueError("You must be 18 or older")

print("Access granted")