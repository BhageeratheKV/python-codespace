def countcharactertype(str):
    vowels=0
    consonant=0
    specialchar=0
    digit=0
    for i in range(0,len(str)):
        ch=str[i]
        if((ch>='a' and ch<='z')):
            ch=ch.lower()
            if[ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u']:
                vowels+=1
            else:
                consonant+=1
        elif (ch>='0' and ch<='9'):
            digit+=1
        else:
            specialchar+=1
    print("vowels:",vowels)
    print("consonant:",consonant)
    print("digit:",digit)
    print("special charcter:",specialchar)
str=input ("enter first string:");
countcharactertype(str)
