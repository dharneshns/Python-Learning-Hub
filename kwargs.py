def person(name, **data):

    print(name)

    for i,j in data.items():
        print(i, j)



person('Dharnesh', age=21, city = 'Bengaluru', mob = 9876543210)