def add(a, b):
    return a + b
  def sub(a, b):
    return a - b
    # Custom package
    
from mypackage import add, sub

print("Addition:", add.add(10, 5))
print("Subtraction:", sub.sub(10, 5))
