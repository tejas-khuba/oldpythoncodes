class Point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y

class Rectangle:
    def __init__(self,width,height,x,y):
        self.height=height
        self.width=width
        self.corner=Point(x,y)

    def findcenter(self):
        center=Point()
        center.x=(self.corner.x+self.width)/2
        center.y=(self.corner.y+self.height)/2
        print(f"The centre of the rectangle is ({center.x},{center.y})")
        return center
    
    def findarea(self):
        return self.width*self.height
    
    def findperimeter(self):
        return 2*(self.width+self.height)

r1=Rectangle(10,6,0,0)
r1.findcenter()
print(r1.findarea())
print(r1.findperimeter())
