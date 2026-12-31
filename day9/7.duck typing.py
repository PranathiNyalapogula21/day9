class dog:
    def sound(self):
        print("dog makes: bark")
class cat:
    def sound(self):
        print("cat makes:meow")
class cow:
    def sound(self):
        print("cow makes:moo")
def make_sound(obj):
    obj.sound()

obj1=dog()
obj2=cat()
obj3=cow()

make_sound(obj1)
make_sound(obj2)
make_sound(obj3)