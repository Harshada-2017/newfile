class InvalidException(Exception):
    pass

age=15
try:
    if age<18:
        raise ValueError("Not eligilbe")
except ValueError as e:
    print("no access,",e)

finally:
    print("access granted")