class Item:
	def __init__(self, id):
		self.id=id
	def use(self, context):
		context.level.getBlock(*context.place_pos).interact()
	def create(self):
		item = self.__class__.__new__(self.__class__)
		item.__init__(self.id)
		return item