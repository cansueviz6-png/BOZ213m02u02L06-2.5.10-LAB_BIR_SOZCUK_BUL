# Find a Word
word = input("Enter the word you want to find: ").upper()
strn = input("Enter the string to search in: ").upper()
found = True
start = 0
for char in word:
    # Search for the letter, beginning from 'start'
    pos = strn.find(char, start)
    if pos < 0:
        found = False
        break
    # Continue after the letter we found
    start = pos + 1
if found:
    print("Yes")
else:
    print("No")
