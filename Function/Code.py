def printName(fName, lName):
    print("Hello : ", fName, lName)
printName("Sujan", "Ghosh")

# Lambda Function (Used to write one line function)
# Normal format
def add(a, b):
    return(a+b)
print(add(2, 4))
# Lambda format
add = lambda a, b : a + b
print(add(2, 4))

square = lambda x : x*x
print(square(4))

# Map Function (Used to apply function to all values of a iteration)
# Normal format
nums = [1, 2, 3, 4]
result = []
for i in nums:
    result.append(i*2)
print(result)
# Using map and lambda
nums = [1, 2, 3, 4]
result = list(map(lambda x : x*2, nums))
print(result)

arr = [2, 4, 6, 8]
ans = list(map(lambda x : x*x, arr))
print(ans)

# Filter function
arr = [1, 2, 3, 4, 5, 6]
ans = list(filter(lambda x : x%2 == 0, arr))
print(ans)