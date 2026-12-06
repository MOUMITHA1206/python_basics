position=int(input("enter the position:"))
fib1=0
fib2=1
fibanacci=0
for i in range(1,position+1):
    fibanacci=fib1+fib2
    fib1=fib2
    fib2=fibanacci
print(f"fibanacci at {position} position is {fibanacci}")  