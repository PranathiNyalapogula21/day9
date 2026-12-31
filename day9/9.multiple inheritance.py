class father:
    def __init__(self,father_name,father_occupation):
        self.father_name=father_name
        self.father_occupation=father_occupation

    def display_father(self):
        print("father name:",self.father_name)
        print("father occupation:",self.father_occupation)

class mother:
    def __init__(self,mother_name,mother_occupation):
        self.mother_name=mother_name
        self.mother_occupation=mother_occupation

    def display_mother(self):
        print("mother name:",self.mother_name)
        print("mother occupation:",self.mother_occupation)

class child(father,mother):
    def __init__(self,father_name,father_occupation,mother_name,mother_occupation,child_name):
        father.__init__(self,father_name,father_occupation)
        mother.__init__(self,mother_name,mother_occupation)

        self.child_name=child_name

    def display_child(self):
        print("child name:",self.child_name)

obj=child("ramesh","engineer","lakshmi","teacher","pranathi")
obj.display_father()
obj.display_mother()
obj.display_child()

