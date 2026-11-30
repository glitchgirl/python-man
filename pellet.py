class Pellet:
	def __init__(self, points=1, x=0, y=0):
		self.points = points
		self.collected = False
		self.x = x
		self.y = y

	def collect(self):
		if self.collected:
			return 0
		self.collected = True
		return self.points
