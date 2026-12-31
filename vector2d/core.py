class Vector2D:

    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"

    def length(self):
        return (self.x*self.x + self.y*self.y)**0.5

    def __add__(self,other):
        return Vector2D(self.x+other.x , self.y + other.y)

    def __eq__(self,other):
        if not isinstance(other, Vector2D):
            return NotImplemented

        if self.x == other.x and self.y == other.y:
            return True
        return False

    def __mul__(self,k):
        return Vector2D(k*self.x,k*self.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x , self.y - other.y)