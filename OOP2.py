class Rectangle():
    def __init__(self, l, w):
        self.length = 1
        self.width = w

    def rectangle_area(self):
        return self.length*self.width
    
newRectangle = Rectangle(12, 10)
print("Dimension of rectangle - Length : %d Width : %d" % (newRectangle.length, newRectangle.width)) 
print("Area of rectangle :", newRectangle.rectangle_area())   

class Rectangle():
    def __init__(self, l, w):
        self.length = 1
        self.width = w

    def rectangle_peri(self):
        return 2*(self.length+self.width)
    
newRectangle = Rectangle(12, 10)
print("Dimension of rectangle - Length : %d Width : %d" % (newRectangle.length, newRectangle.width)) 
print("Perimeter of rectangle :", newRectangle.rectangle_peri()) 
