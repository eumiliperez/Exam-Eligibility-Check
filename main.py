#Write a program to check whether the student can take an exam or not. 
# Students will be allowed only in two conditions: 
# If they have a medical cause (‘Y’ for yes and ‘N’ for no). If yes, then they will be allowed. 
# If No, then check attendance If attendance is above 75, then allowed; otherwise, not allowed.

Medical_Cause=str(input("enter y for yes, n for no."))

if Medical_Cause=="y":
    print("yes you are allowed")
else:
    if Medical_Cause=="n":
        attendance=int(input("enter your attendance"))
        if attendance<75:
            print("not allowed")
        else:
            print("allowed")