def sayHello(name='Brandley'):
    print(f'Hello {name}')
    
sayHello('Dennis')
sayHello()

def getSum(num1,num2):
    total = num1 + num2
    return total

num = getSum(3,4)

print(num)

getSum = lambda num1,num2 : num1 + num2
print(getSum(10,3))

