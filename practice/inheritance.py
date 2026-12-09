#single:one sub class access the properties of one super class
class parent:
    parentattr = 100
    def parentmethod(self):
        print("calling parent method")
    def setattr(self,attr):
        parent.parentattr = attr
    def getattr(self):
        print("parent attribute:",parent.parentattr)
class child(parent):
    def __init__(self):
        print("calling child constructor")
c = child()
c.parentmethod()
c.getattr()
c.setattr(200)
c.getattr()


#multiple:when one sub class access the properties of more than one super class

class parent:
    def parentmethod(self):
        print("calling parent method")
class parent1:
    parentattr = 100
    def setattr(self,attr):
        parent1.parentattr = attr
    def getattr(self):
        print("parent attribute:",parent1.parentattr)
class child(parent,parent1):
    def __init__(self):
        print("calling child constructor")
    def childmethod(self):
        print("calling child method")
c = child()
c.parentmethod()
c.childmethod()
c.getattr()
c.setattr(200)
c.getattr()
