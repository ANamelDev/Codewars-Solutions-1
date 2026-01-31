# Solution for Even or Odd
number = int(input("Enter number"))

if number % 2 == 0:
    print("Even")
else:
    print("Odd") 


# Solution for Convert Number to a String
newNumber = 100
stringNumber = str(newNumber)
print(stringNumber)
print(type(stringNumber))


# Solution for Remove String Spaces
spaceText = "8 j 8   mBliB8g  imjB8B8  jl  B"
print(spaceText)
noSpaceText = spaceText.replace(" ", "")
print(noSpaceText)

# Solution for Vowel Count
def get_count(spaceText):
    return sum(1 for char in spaceText if char in 'aeiouAEIOU')
print(get_count(spaceText))