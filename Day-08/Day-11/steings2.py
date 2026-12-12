#string operations
# 1. string concatination
# 2. string Repetation
# string concatination : it joins the multiple strings as single  string using  '+' opertor 
firstname = 'velugu'
lastname = 'charan '
fullname = firstname +" "+lastname 
print(fullname )
#string Repetation :It repets same string specified times using * operator
print(fullname+fullname+fullname)
s = 'codegnan'
print(s*10)
print("-"*50)
print("*"*70)
print(0*50)
print('0'*30)

#check wheather the string contains vowel or not 
name = input()
if  'a'in name or 'e'in name or 'o' in name or 'u'in name:
    print("vowel present in name ")
else:
    print ("vowel in present ")
    