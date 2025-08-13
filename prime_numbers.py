def is_prime():
    user_Num = int(input("Enter a number:"))
    if user_Num  > 1:
        print("is not a Prime number")
        return (False)
    for i in range(1, user_Num, 2):
        print(i)
    if user_Num  >= 1:
        print("is a Prime number")
        return (False)
    return (True)
is_prime()
        
    