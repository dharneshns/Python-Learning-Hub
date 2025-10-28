def update(lst):
    print(id(lst))
    
    #x = 8
    lst[1] = 45
    #print(id(x))
    print(id(lst))
    print("lst",lst)
lst = [10,20,30]
print(id(lst))
update(lst)
print("lst",lst)