import net.mcpy.world.block.Blocks as Blocks
from net.mcpy.world.block.Block import Block
from net.mcpy.world.block import BlockUpdateResult
import threading

class Chunk:
	def __init__(self, x, y, z):
		self.x=x
		self.y=y
		self.z=z
		self.blocks={}
		self.dirty=False
		self.lock=threading.Lock()
	def __eq__(self, other):
		if not isinstance(other, Chunk):
			return NotImplemented
		return (self.x==other.x and self.y==other.y and self.z==other.z)
	def __hash__(self):
		return hash((self.x, self.y, self.z))
	def getBlock(self, x,y,z, map_x, map_y, map_z):
		try:
			return self.blocks[(x,y,z)]
		except:
			return Blocks.AIR.create(map_x,map_y,map_z)
	def setBlock(self,x,y,z,map_x, map_y, map_z, block, update=False):
		if isinstance(block, Block):
			with self.lock:
				if block.id.path!="air":
					self.blocks[(x,y,z)]=block.create(map_x,map_y,map_z)
				else:
					self.blocks.pop((x,y,z),None)
				if update:
					self.dirty=True
	def setBlockState(self, x, y, z, state_id, state, update):
		with self.lock:
			block_key=(x,y,z)
			if block_key in self.blocks:
				self.blocks[block_key].setState(state_id, state)
			if update:
				self.dirty=True
	def update(self, x, y, z, update, level):
		with self.lock:
			block_key=(x,y,z)
			if block_key in self.blocks:
				if update and self.blocks[block_key].update(level)==BlockUpdateResult.SUCCESS:
					self.dirty=True
					return BlockUpdateResult.SUCCESS
	@staticmethod
	def parseBlockPos(x,y,z):
		return x // 8, y // 16, z // 8
