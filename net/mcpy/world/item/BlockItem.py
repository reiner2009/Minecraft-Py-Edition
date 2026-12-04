from net.mcpy.world.item.Item import Item
import net.mcpy.world.block.Blocks as Blocks
import net.mcpy.game.GameTickThread as GameTickThread

class BlockItem(Item):
	def __init__(self, id, block):
		super().__init__(id)
		self.block=block
	def use(self, context):
		place_x, place_y, place_z=context.place_pos
		level=context.level
		if place_x!=None and place_y!=None and place_z!=None and (level.getBlock(*context.place_pos)==Blocks.AIR or level.getBlock(*context.place_pos)==Blocks.VOID):
			if level.getBlock(*context.place_pos).placeableBlockDuringInteraction():
				level.setBlock(*context.place_pos, self.block)
				level.getBlock(*context.place_pos).onPlace(*context.place_pos, *context.break_pos, context.entity, context.level)
				with level.lock:
					level.dirty = True
				GameTickThread.client_tick_event.set()
			else:
				level.getBlock(*context.place_pos).interact()
	def create(self):
		item = self.__class__.__new__(self.__class__)
		item.__init__(self.id, self.block)
		return item
