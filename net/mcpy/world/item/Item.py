class Item:
	def __init__(self, id):
		self.id=id
	def use(self, context):
		pass
	def create(self):
		item = self.__class__.__new__(self.__class__)
		item.__init__(self.id)
		return item