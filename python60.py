class MyClass:
    def __init__(self, value):
        self._value = value
    
    def show(self):
        print(f"Value is")
    
    @property
    def value(self):
        return self._value