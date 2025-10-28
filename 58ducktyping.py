class pycharm:

    def execute(self):
        print("compiling")
        print("Running")

class MyEditor:
    def execute(self):
        print("Spell Check")
        print("Convention check")
        print("compiling")
        print("Running")

class laptop:
    def code(self,ide):
        ide.execute()

ide = MyEditor()

lap1 = laptop()
lap1.code(ide)
