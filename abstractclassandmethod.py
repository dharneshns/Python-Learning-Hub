from abc import ABC, abstractmethod
class computer(ABC):
    @abstractmethod
    def process(self):
        pass

class laptop(computer):
    def process(self):
        print("It's running")


class programmer:
    def work(self, com):
        print("Solving bugs")
        com.process()


com1 = laptop()

prog1 = programmer()
prog1.work(com1)
#com1.process()
        