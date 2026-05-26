sub_1=int(input("enter your marks:"))
sub_2=int(input("enter your marks:"))
sub_3=int(input("enter your marks:"))
total=sub_1+sub_2+sub_3
print("your total marks is",total)
avg=int(total/3)
print("your avg is",avg)
valid_range=range(0,101)
if avg not in valid_range:
    print("invalid input")
elif avg in range(91,101):
    print("your grade is a1")
elif avg in range(81,91):
    print("your grade is a2")
