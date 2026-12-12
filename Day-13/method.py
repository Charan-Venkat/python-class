lst = [1,2,3,4]
lst.append(100)
print(lst)
lst.append([10,20,30])
print(lst)
lst.insert(0, 200)
print(lst)
lst.extend(['a','b','c'])
print(lst)

# element removing method
#remove (ele): It removes the first occurence of specified  element from list, othervise value Error
#pop(pos): it remove and return the specified position  element from list, otherwise by default it remove the last element 
lst = [1,2,3,4,2]
lst.remove(2)
print(lst)
#lst.remove(100)
print(lst)
lst = [1,2,3,4,2]
val = lst.pop(0)
print(val, lst)
print(lst.pop(),lst)
#print(lst.pop(10))
 
 
empty = []
val = empty.pop()
print(val)