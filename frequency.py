def character_frequency(s):
    frequency={}
    for char in s:
        if char in frequency:
            frequency[char]+=1
        else:
            frequency[char]=1 
            return frequency
    user_string=input("enter string:")
    frequency=character_frequency
    print("character frequencies")
    for char,count in frequency.items(): 
        print(f"{char}:{count}")