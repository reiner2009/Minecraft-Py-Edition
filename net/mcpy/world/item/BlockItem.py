from net.mcpy.world.item.Item import Item
from net.mcpy.world.block import Blocks
import net.mcpy.game.GameTickThread as GameTickThread
from net.mcpy.world.block import PlaceResult
from net.mcpy.world import InteractionResult

class BlockItem(Item):
	def __init__(self, id, block):
		super().__init__(id)
		self.block=block
	def use(self, context):
		place_x, place_y, place_z=context.place_pos
		level=context.level
		if place_x!=None and place_y!=None and place_z!=None and (level.getBlock(*context.place_pos)==Blocks.AIR or level.getBlock(*context.place_pos)==Blocks.VOID):
			if level.getBlock(*context.break_pos).placeableBlockDuringInteraction():
				level.setBlock(*context.place_pos, self.block)
				place_result = level.getBlock(*context.place_pos).onPlace(*context.place_pos, *context.break_pos, context.entity, context.level)
				if place_result==PlaceResult.FAIL:
					level.setBlock(*context.place_pos, Blocks.AIR)
				with level.lock:
					level.dirty = True
				if place_result==PlaceResult.SUCCESS:
					GameTickThread.client_tick_event.set()
			else:
				if level.getBlock(*context.break_pos).interact(context.level)==InteractionResult.SUCCESS:
					GameTickThread.client_tick_event.set()
	def create(self):
		item = self.__class__.__new__(self.__class__)
		item.__init__(self.id, self.block)
		return item
