#dictionary characterstics
# 1 ordered collection 
details = {'name':'babu', 'age':20,'course':'python'}
print(details)
#dictionary key are unique
# if dictionary contains multiple items with same , in this case that key is updates with 
#                                   last defined value
details = details = {'name':'babu','course':'python', 'age':20, 'course':'java '}
print(details)
# mutable data types can't be used as keys 
details = {'name':'babu','course':'python', (1,2,3):20, 'course':'java '}
print(details)
# Access dictionary value through the keys 
details  = {'name':'babu','course':'python', 'age':20, 'course':'java ','location':'Hyderabad'}
print(details['name'])
print(details['course'])
print(details['location'])# it raises keyerror location not exists in dictionary

#mutable
#update dictionary values,and items Assignment 
details = {'name':'babu','course':'python', 'age':20, 'course':'java '}
details['name']= '$babu'
print(details)
details['course']='SQL'
print(details)
# item assignment 
details ['location']= 'INDIA'
details['age']+=1
print (details)