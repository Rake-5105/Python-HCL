numbers = [10, 20, 30, 40, 50]

print ("Original List:", numbers)

first = numbers [0]

for i in range (len (numbers) - 1) :
    numbers[i] = numbers [i + 1]

numbers [-1] = first

print ("After Rotation:", numbers)

print ("Traversing the List:")
for n in numbers:
    print (n)