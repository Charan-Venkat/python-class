# items adding method 
# update (new_dict): the old_dictionary items update with new dictionary items 
details = {'name':'babu','course':'python','age':20}
details.update( {'location':'india','course':'da '})
print(details)
# item removing methods 
# 1.pop (key):it returns the value and remove the specified key item
# 2. popitem(): it remove and remove last item 
# 3. clear (): it removes the all items from dictionary

details =  {'name':'babu','course':'python','age':20}
print(details.pop('course'))
print(details)
print(details.popitem)
print(details)
print(details.clear())
print(details)