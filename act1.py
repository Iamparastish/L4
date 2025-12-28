string = input("Enter your string :")
char = input("Enter your char :")

i = 0 
count = 0 

while i < len(string):
    if string [i] == char:
        count = count + 1 
    i = i + 1 
print("Your char has appeared" ,count, "times :") 
