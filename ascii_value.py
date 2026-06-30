#Theory
#ord() function returns ASCII value

print(ord('A'))                 #Output:65

print(ord('a'))                 #Output:97

print(ord('0'))                 #Output:48

print(ord('@'))                 #Output:64 

#chr() function converts ASCII back yo character

print(chr(65))                  #Output:A

print(chr(97))                  #Output:a

print(chr(48))                  #Output:0

print(chr(64))                  #Output:@

#Code for ASCII value checker programme

print("ASCII Value Checker:")

#Get user input

char=input("Enter a single character:")

#Validate: Check if exactly one character

if type(char)is str and len(char)==1:
         print("Valid input!")
else:
        print("Error:Please enter exactly ONE character!") 

#Get ASCII value

ascii_val=ord(char)

#Display the result

print("Character:", char)

print("ASCII Value", ascii_val)

#Identify character type using ASCII ranges

if ascii_val>=65 and ascii_val<=90:
        print("Type: Uppercase letter")
elif ascii_val>=97 and ascii_val>=122:
        print("Type: Lowercase letter ")
elif ascii_val>=48 and ascii_val<=57:
        print("Type: Digit")
elif ascii_val==32:
        print("Type: Space")
else:
        print("Type:Special character")