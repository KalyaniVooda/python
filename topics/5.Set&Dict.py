s = set()
s = {1,2,3,4,3,2,1,7} #s: {1, 2, 3, 4, 7}
#set properties
#1.unordered
e = {100,4000,5000,1,2,5,6}
print('s:',s) #e: {4000, 1, 2, 100, 5, 6, 5000}
#2.mutuable
s.add('abcd')
print('s:',s)#s: {1, 2, 3, 4, 7, 'abcd'}
#3.unique elements
print(f's = {s}')#s = {1, 2, 3, 4, 7, 'abcd'}
#4.immutable elements only allowed(only immutable data types only allowed inside the set)
e.add('setoper')
print(f'e ={e}')# ={4000, 1, 2, 100, 5, 6, 5000, 'setoper'}
#no indexing and no slicing
#operations on sets
vowels = {'a','e','i','o','u'}
conso = {'j','f','c','d'}
alphabets = {'b','j','k','d'}
#1.membership testing
print(f'e = {'a' in vowels}')#e = True
print(f'e = {'a' not in vowels}')#e = False

#2.union
vowels.union(conso)
print('union :',vowels.union(conso))#union : {'c', 'd', 'u', 'a', 'i', 'j', 'o', 'f', 'e'}

#3.intersection
conso.intersection(alphabets)
print('intersection :',conso.intersection(alphabets))#intersection : {'j', 'd'}

#4.difference
conso.difference(alphabets)
print('difference:',conso.difference(alphabets))#difference: {'c', 'f'}

#5.symmetricdifference
conso.symmetric_difference(alphabets)
print('symmetric_difference:',conso.symmetric_difference(alphabets))#symmetric_difference: {'c', 'b', 'f', 'k'}

a = {1,2,3,4}
b ={2,4}
#6.subset
a.issubset(b)
print('subset:',a.issubset(b))#subset: False

#7.superset
a.issuperset(b)
print('superset:',a.issuperset(b))#superset: True

#8.disjoint set
vowels.isdisjoint(conso)
print('disjoint:',vowels.isdisjoint(conso))#disjoint: True

#built-in functions
#1.add(elements)
#2.remove(elements)
#3.discard(elements)
#if we remove the elements which is not there in the set with using discard function it doesnot throw error like remove fundtion just give the set
#4.pop()
#5.clear()
#6.union(otherset)
#7.intersection(otherset)
#8.difference(otherset)
#9.symmetric_difference(otherset)
#10.update()
#it is used to do operation like add remove on a set then that set value is updated
#11.difference_update()
#12.intersection_update
#no union update\
#13.difference_update()
#14.symmetric_update()
#15.copy() shallowcopy  deepcopy
#16.isdisjoint()
#17.issubset()
#18.issupeset()
#19 len(set)
#20.min(SET)
#21.max(set)
#22.sorted(set)
#23.sum(set)
#24.set(iterable)

