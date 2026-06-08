test_dict = {"Name": "Shiven", "Age": 14, "Grade": 8, "Eye Color": "Black"}


K = "Shiven"
count = 0
for key in test_dict:
    if test_dict[key]==K:
        count=count+1
print("Frequency of Shiven is", count)        