# index finding methods
# index(ele): It returns the index of first occurance element,value error 
lst = [10,20,30, 1,2,3,20]
ind = lst.index(20)
print(ind)
print(lst.index(20,3))# it start checking from 3rd position
#print(lst.index(100))


# count frequence of element 
# cont (ele): It returns the total occurances of element in list 
lst = [1,2,3,4,4,4,3,2]
print(lst.count(4))
print(lst.count(100))