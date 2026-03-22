name = "Janvi"
print(len(name))

#It's convert the string into upper character
print(name.upper())

#It's convert the string into lower character
print(name.lower())


#It's remove only last trailling characters not first
a = "!!woooow!!!!!!"
print(a.rstrip("!"))

#It's replace string with another string
print(a.replace("!!woooow!!!!!!", "Mahi"))


Str = "How are you?"
print(str.split(" "))

#First letter convert into the capital letter 
info = "i am frOm sAgar"
print(info.capitalize())

#Aligns the string to the center as per the parameters by the user
str1 = "Welcome to the janvi's world"
print(len(str1))
print(len(str1.center(50)))

#Return the number of times the given value has occured 
print(a.count("w"))

#Check the string ends with value and return true or false
print(a.endswith("!!!"))

str2 = "Welcome to the Console !!!"
print(str2.endswith("to", 4, 10))

#Check the string start with value and return true or false
print(a.startswith("!!!"))

#If find the value and return the index where it is present if absent so return the -1.
print(str2.find("t"))

#Find the occurance and return the index other wise raise an exception
#print(str1.index("present"))

#Alphanumeric string A-Z a-z 0-9 return true
print(str1.isalnum())

#Character or punctuations return true if numbers so return false
print(str1.isalpha())

#It's convert the string into lower character
print(str2.islower())

#Character and numbers print and tags include return the false
str3 = "Happy new year\n"
print(str3.isprintable())

str4 = "Happy new year"
print(str4.isprintable())

#It's read only white space other wise return false
str5 = "          "
print(str5.isspace())

#Use for checking first letter is capital 
print(str4.istitle())

#It's convert the string into upper character
print(str4.isupper())

#It's convert the lower to upper case and upper to lower case
print(str3.swapcase())

#Convert the fisrt letter capital 
print(str4.title())