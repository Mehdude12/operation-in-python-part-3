print("Please enter marks for al five subjects: ")
maths = int(input())
english = int(input())
science = int(input())
SST = int(input())
computer = int(input())
total = maths + english + science + SST + computer
avg = int(total / 5)
valid_range = range(0, 101)
print("Passing grades:")
print("A1,A2,A3,B1,B2,C1,C2\n")
print("Failing Grades:")
print("D,E,F\n")
if avg not in valid_range:
    print("!nput_€rror")
elif avg in range(91, 101):
    print("your grade is A1")
elif avg in range(81, 91):
    print("your grade is A2")
elif avg in range(71, 81):
    print("your grade is B1")
elif avg in range(61, 71):
    print("your grade is B2")
elif avg in range(51, 61):
    print("your grade is C1")
elif avg in range(41, 51):
    print("your grade is C2")
elif avg in range(31, 41):
    print("your grade is D")
elif avg in range(21, 31):
    print("your grade is E")
elif avg in range(0, 21):
    print("your grade is F")
