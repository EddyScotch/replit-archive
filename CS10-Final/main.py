### 2020Fa CS10 With-Computer Final Exam: Python
def can_exit(i, L):
	""" Return whether you can exit from the maze from the current position;
	I is the index encoding the current position
	L is the maze

	>>> can_exit(0, [3, 9, 9, 0])
	True
	>>> can_exit(0, [1, 3, 5, 10, 2, 10, 10, 0])
	True
	>>> can_exit(0, [10, 0])
	False
	
	>>> can_exit(0, [7, 3, 0])
	False
	>>> can_exit(0, [1, 3, 2, 2, 5, 0])
	False
	>>> can_exit(0, [1, 2, 5, 1, 10, 7, 0])
	False
	"""
	if i < 0: return False # if index is negative (player jumps backwards out of bounds)
	if i >= len(L): return False # if index is larger than the length of the list (player jumps forwards out of bounds)
	if L[i] == 0: return True # base case, if the value is 0, player escapes
	else: return can_exit(i - L[i], L) or can_exit(i + L[i], L) # recursion, jump forward and jump backwards
	


class Stack:
	end = "!"
	
	def __init__(self):
		self.stack = []
	
	def push(self, arg):
		self.stack += [arg]
	
	def pop(self):
		self.stack.pop()
	
	def __str__(self):
		return self.end + str(self.stack)[1:-1] + self.end
		