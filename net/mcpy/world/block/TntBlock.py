from net.mcpy.world.block.FallingBlock import FallingBlock
from net.mcpy.world.block import BlockUpdateResult

class TntBlock(FallingBlock):
	def __init__(self, id):
		super().__init__(id)
	def onPlace(self, px,py,pz,bx,by,bz, entity, level):
		from net.mcpy.game import GameTickThread
		GameTickThread.addEvent(lambda:level.explode(*self.pos, 5))
		GameTickThread.addEvent(lambda:GameTickThread.client_tick_event.set())
		return BlockUpdateResult.PASS
