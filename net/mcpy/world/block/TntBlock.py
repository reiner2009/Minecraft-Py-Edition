from net.mcpy.world.block.FallingBlock import FallingBlock
from net.mcpy.world.block import BlockUpdateResult

class TntBlock(FallingBlock):
	def __init__(self, id):
		super().__init__(id)
	def onPlace(self, px,py,pz,bx,by,bz, entity, level):
		level.explode(*self.pos, 5)
		return BlockUpdateResult.SUCCESS
