'''
Python Decorators
'''

def greet(fx):
    def mfx(*args, ** kwargs):
     print("good morning")
     fx(*args, ** kwargs)
     print("Thanks for using this funciton " )
    return mfx

@greet
def hello():
    print("HEllo World")
@greet
def add(a, b):
    print(a + b)

hello()
add(5, 6)
#or you can also do this 
# greet(hello)() 
# greet(add)(5,6)
