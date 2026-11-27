class Board:
	def __init__(self, num_cols = 10, num_rows = 20, cell_item = None, grid = None):
		assert num_cols is not None and num_rows is not None
		assert type(num_cols) == int and type(num_rows) == int
		assert num_cols >= 0 and num_rows >= 0
		self._num_rows = num_rows
		self._num_cols = num_cols
		if grid:
			assert num_cols * num_rows == len(grid)     self._grid = grid[]
		else:
			self._grid = [cell_item for _ in range(num_cols * num_rows)]
			
	def get_col(self, x):
		board_col = []
		for i in self._num_rows:
    """num = x
    board_col = board_col.append(self.grid(num))
    num += x + self.num_rows
    """
		board_col = board_col.append(self._grid(x+(self._num_cols * (i-1))))
		return board_col