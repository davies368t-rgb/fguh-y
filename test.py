test = {'t1':'cool','t2':'kool','t3':'sool','t4':'kool','t5':'cool','t6':'rool'}
n=0

t13=input("input a string: ")
if t13 not in test.values():
    print("string not in list")
else:
    for key,value in test.items():
        if t13 == value:
            n+=1
print("string appears",n,"times")