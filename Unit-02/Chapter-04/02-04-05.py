S = int(input("What is your yearly salary? : "))

if S <= 0:
    print("invalid number. ")
elif S <= 55867:
    print("Your in the 1st tax bracet.")
elif S <= 111733:
    print("Your in the 2nd tax bracet.")
elif S <= 173205:
    print("Your in the 3rd tax bracet.")
elif S <= 246752:
    print("Your in the 4th tax bracet.")
else:
    print("Your in the 5th tax bracet.")

