#Demonstrate the floating-point precision issue by calculating 0.1 + 0.2 and explaining why the result isn't exactly 0.3.

value1 = 0.1
value2 = 0.2

result = value1 + value2

print("The result of 0.1 + 0.2 is 0.3:")
if result == 0.3:
    print("The result is exactly 0.3")
else:
    print("The result is not exactly 0.3, it is:", result)
   