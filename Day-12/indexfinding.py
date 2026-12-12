s = "The sky is blue and ocean is blue"
#index(sub_str): It  returns the first occurance sub_string index position if exists,otherwise,valueerror
#find(sub_str): It  returns the first occurance sub_string index position if exists,otherwise,-1

s = "The sky is blue and ocean is blue"
print(s.index('e'))
print(s.index('is'))
#print(s.index('z'))
print()


s = "The sky is blue and ocean is blue"
print(s.find('e',5))#it start checking from 5th position
print(s.index('is',10))
print(s.index('e',-1))#it start checking  from end of string
print(s)