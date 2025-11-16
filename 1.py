class My_class:

    __ClassVar = 27

    def __mymeth(self):
        print("My method in class")
    def hello(self):
        print(My_class.__ClassVar)

Foo = My_class()
Foo.hello()
Foo.__mymeth