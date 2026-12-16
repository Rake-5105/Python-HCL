string = input("Enter a string: ")

vowels = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}

for i in string.lower():
    if i in vowels:
        vowels[i] += 1
print("Vowel count:", vowels) 
print("Total vowels:", sum(vowels.values()))