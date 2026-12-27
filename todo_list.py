todo=['pack your bag','pack laptop','keep charger']
todo.append("add water bottel")
todo.append("keep your wallet")
print(f"total tasks{todo}")

todo.remove("pack your bag")
if 'pack laptop' in todo:
    print("hey you forgot to pack laptop come back and pack laptop")
print(f"remaining tasks")
for task in todo:
    print(task)    