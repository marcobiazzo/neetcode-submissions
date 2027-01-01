

# so I am thinking of a DS with 2 lists, one list has the values and the other has the minimums 

# and when we are removing an element on top of the stack we are also removing the correspondent minimum

# the top of the stack will be the end of the list and everytime we pop an element from the stack we also pop it from the mins list so our mins list is always up to date



class MinStack:

    def __init__(self):

        self.vals = []
        self.mins = []
        

    def push(self, val: int) -> None:

        self.vals.append(val)

        if len(self.mins) == 0:
            self.mins.append(val)
        else:
            new_min = min(self.mins[-1], val) # we get the new min value that is the smallest among the current minimun and the new val to append
            self.mins.append(new_min) # now the self.mins has the updated value
        

    def pop(self) -> None:

        # pop is easy we just pop from the end both our DS
        self.vals.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.vals[-1]
        

    def getMin(self) -> int:
        return self.mins[-1]
        
