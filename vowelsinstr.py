string=input("enter the string:")
vowels="aeiouAEIOU"
count=0
for i in string:
    for j in vowels:
        if i == j:
          count+=1
print (f"print the count of vowels in string{count}")