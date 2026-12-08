p=float(input("enter principal amount:"))
t=float(input("enter time(in years):"))
r=float(input("enter annual interest rate (%):"))

amount=p*((1+r/100)**t)
ci=amount-p
print("compound intrest=",round (ci,2))
 
