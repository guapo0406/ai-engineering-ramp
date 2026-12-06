equation = input("Enter an equation: ")
x,y,z = equation.split(' ')
leftNumber = float(x)
rightNumber = float(z)
answer = 0.0
match(y):
    case('+'):
        answer = leftNumber + rightNumber
    case('-'):
        answer = leftNumber - rightNumber
    case('*'):
        answer = leftNumber * rightNumber
    case('/'):
        answer = leftNumber / rightNumber

print(f"{answer:.1f}")