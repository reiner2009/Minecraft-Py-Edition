import copy
from net.mcpy.world.block import BlockUpdateResult
from net.mcpy.world import InteractionResult

class Block:
	def __init__(self, id):
		self.id = id
		self.pos = (0,0,0)
		self.state_id=""
		self.block_state = {self.state_id:"", "all":[""]}
	def __eq__(self, other):
		return self.id==other.id
	def __hash__(self):
		return hash(self.id)
	def create(self, x, y, z):
		block = self.__class__.__new__(self.__class__)
		block.__init__(self.id)
		block.pos = (x, y, z)
		block.state_id = self.state_id
		block.block_state = copy.deepcopy(self.block_state)
		return block
	def getState(self):
		return self.block_state[self.state_id]
	def getBlockState(self):
		return self.block_state
	def getStates(self):
		return self.block_state["all"]
	def setState(self, state_type, state):
		self.block_state[state_type]=state
	def onPlace(self, px,py,pz,bx,by,bz, entity, level):
		return BlockUpdateResult.SUCCESS
	def onBreak(self, level):
		pass
	def placeableBlockDuringInteraction(self):
		return True
	def interact(self, level):
		return InteractionResult.PASS
	def update(self, level):
		return BlockUpdateResult.PASS
