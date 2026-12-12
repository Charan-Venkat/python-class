#spliting string into substrings 
# -split(sub_str):It splits the string into list of substrings, by default it splits at space 
s = "The sky is blue ocean is blue "
print(s.split())
print(s.split('is '))
print(s.split('blue'))
print(s.split('z'))