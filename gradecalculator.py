subject1=int(input("enter the marks of subject1:") )
subject2=int(input("enter the marks of subject2:") )
subject3=int(input("enter the marks of subject3:") )
average=(subject1+subject2+subject3)/3
if average>=90:
    print("grade A+")
elif average>=80:
    print("grade A")
elif average>=70:
    print("grade B")
elif average>=50:
    print("grade D") 
else:
    print("fail")          
