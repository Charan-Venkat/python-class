### Dictionary methods 
#- Accessing values 
#- get (key,default ): it returns the values, if key exists othewise, it default value 
#get keys values and items 
# key ():it returns the list of dictonary  keys 
# values():it returns the  list of dictionary values 
# items (): it returns the list of tuple key - value fairs 
details = {'name':'babu','course':'python','age':20}
print(details.get ('name'))
print(details.get ('course','java'))
print(details.get('location'))
print(details.get('location','india'))

details = {'name':'babu','course':'python','age':20}
print(details.keys ())
print(details.values())
print(details.items())
