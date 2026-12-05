from net.mcpy.game import GameTickThread
from net.mcpy.world import InteractionResult

class Item:
	def __init__(self, id):
		self.id=id
	def use(self, context):
		if context.level.getBlock(*context.break_pos).interact(context.level)==InteractionResult.SUCCESS:
			GameTickThread.client_tick_event.set()
	def create(self):
		item = self.__class__.__new__(self.__class__)
		item.__init__(self.id)
		return item
