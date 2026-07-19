class Stack():
    def __init__(self):
        self.stackList = []
        self.topOfStack = 0

    def push(self, dataToBeAdded):
        self.stackList.append(dataToBeAdded)
        print(f'{dataToBeAdded} has been added')
        self.topOfStack += 1

    def pop(self):
        if len(self.stackList) == 0:
            return False
        
        else:
            valuePopped = self.stackList.pop(-1)
            return valuePopped
        
userInput = input('Enter a sentence with brackets: ')

open = ['(', '{', '[', '<']
close = [')', '}', ']', '>']

bracketStack = Stack()

isValid = True

def isBalancedString():
    global isValid

    for i in userInput:
        if i in open:
            bracketStack.push(i)

        elif i in close:
            characterPopped = bracketStack.pop()

            if characterPopped == False or open.index(characterPopped) != close.index(i):
                isValid = False
                #print('Your sentence is not balanced')
                return

isBalancedString()

if isValid:
    print('Your sentence is balanced')

else:
    print('Your sentence is not valid')