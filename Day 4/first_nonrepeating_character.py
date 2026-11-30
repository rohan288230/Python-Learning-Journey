#String me first non repeateing character find karo
string = input("Enter a string : ")
for ch in string:
    count = 0
    for char in string : 
        if ch == char:
            count += 1

    if count == 1:
        print(f"The fist non-repeating character : {ch}")
        break
else :
    print("No non-repeatinf characters found.")