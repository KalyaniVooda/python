def single_insert_or_delete(s1,s2):
    if len(s1.lower()) == len(s2.lower()):
        if s1.lower()  == s2.lower():
            return 0
        else:
            return 2
    else:
        if abs(len(s1) - len(s2)) == 1:
            if s2[0].lower() + s1.lower()== s2.lower() or s1[0].lower()+ s2.lower() == s1.lower() or s1.lower() + s2[-1::].lower() == s2.lower() or s2.lower() + s1[-1::].lower() == s1.lower():
                return 1
            else:
                return 2
        else:
            return 2
    
print(single_insert_or_delete("book","boot"))  
print(single_insert_or_delete("dog","dog"))
print(single_insert_or_delete("python","java"))
