class MyClass:
    def __init__(self):
        self.__privateVar = 34

    def __private_method(self):
        print("I'm in a box. I wanna think outside the box so I get out")

    def hello(self):
        print(f"Private variable value: {self.__privateVar}")
        self.__private_method()

foo = MyClass()
foo.hello()