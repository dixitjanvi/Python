a = int(input("Enter a time:"))

if(a<4 or a>12):
    print("Good Morning")
elif(a<12 or a>16):
    print("Good Afternoon")
elif(a<16 or a>18):
    print("Good Evening")
else:
    print("Good Night")