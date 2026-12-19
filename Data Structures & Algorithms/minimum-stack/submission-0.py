class MinStack:

    def __init__(self):
        self.stack=[]
        self.minstack=[]
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minstack:
            self.minstack.append(val)
        else:
            min_val=self.minstack[-1]
            if min_val>val:
                self.minstack.append(val)
            else:
                self.minstack.append(min_val)    



    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

        
    def top(self) -> int:
        top=self.stack[-1]
        return top

        

    def getMin(self) -> int:
        get_min=self.minstack[-1]
        return get_min

        
