def find_mismatch(s1,s2):
    if len(s1.lower()) == len(s2.lower()):
        if s1.lower() == s2.lower():
            return 0
        else:
            count = 0
            for i in range(len(s1)):
                for j in range(len(s2)):
                    if i == j and s1[i].lower() == s2[j].lower():
                        count+=1
                if len(s1) - count == 1:
                    return 1
    else:
       return 2

print(find_mismatch("dog","Dog"))
print(find_mismatch("Hello There","Helloothere"))
print(find_mismatch("Sin","Sink"))
print(find_mismatch("ABC","abc"))
print(find_mismatch("single","MiNGLE"))

              
                
                
                               
                        
