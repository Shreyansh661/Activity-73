class operator:

    def __init__(self,x):
        self.x = x

    def __lt__(self, other):
        if self.x < other.x :
            return f"{self.x} is smaller then {other.x}"
        else:
            return f"{self.x} is greater then {other.x}"
    
    def __eq__(self, value):
        if self.x == value.x:
                return f"{self.x} is equall to {value.x}"
        else:
             return f"{self.x} is not equell to {value.x}"
obj1 = operator(5)
obj2 = operator(4)

print(obj1<obj2)
print(obj1 == obj2)