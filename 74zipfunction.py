names = ("Dharnesh", "Srinivas", "Mithun")
comps = ("GTPL", "DELL", " INTUIT")

zipped = list(zip(names, comps))
#zipped = set(zip(names, comps))
#zipped = dict(zip(names, comps))
for (a,b) in zipped:
    print(a,b)