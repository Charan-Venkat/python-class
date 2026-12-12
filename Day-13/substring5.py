pan = input().upper()
if len(pan) == 10:
    if pan[:5].isalpha() and pan[5:9].isdigit() and pan [-1].isalpha():
        print("valid pan number")
    else:
        print("invalid pan number")

else:
    print("Inavalid pan number")