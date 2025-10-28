

a = 5
b = 0

k = int(input("Enter the number"))
print(k)

try:
    print("Resouce open")
    print(a/b)
    k = int(input("Enter the number"))
    print(k)
    
except ZeroDivisionError as e:
    print("Hey you cannot divide a number by zero", e)

except ValueError as e:
    print("Invalid Input")

except Exception as e:
    print("something went wrong...")

finally:
    print("Resource closed")