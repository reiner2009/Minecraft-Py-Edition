from net.mcpy.world.block import Blocks, BlockUpdateResult
from net.mcpy.world.block.Block import Block

class FenceBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.state_id="fence_state"
        self.block_state = {self.state_id: "cross", "all": ["cross", "x", "z"]}
    def onPlace(self, px,py,pz,bx,by,bz, entity, level):
        return self.update(level)
    def update(self, level):
        self.x, self.y, self.z = self.pos
        self.neighbours = [(self.x + 1, self.y, self.z), (self.x - 1, self.y, self.z), (self.x, self.y, self.z + 1),(self.x, self.y, self.z - 1)]
        if (level.getBlock(*self.neighbours[0]) == Blocks.OAK_FENCE or level.getBlock(*self.neighbours[1]) == Blocks.OAK_FENCE) and (level.getBlock(*self.neighbours[2]) == Blocks.AIR and level.getBlock(*self.neighbours[3]) == Blocks.AIR):
            self.setState(self.state_id, "z")
        elif (level.getBlock(*self.neighbours[2]) == Blocks.OAK_FENCE or level.getBlock(*self.neighbours[3]) == Blocks.OAK_FENCE) and (level.getBlock(*self.neighbours[0]) == Blocks.AIR and level.getBlock(*self.neighbours[1]) == Blocks.AIR):
            self.setState(self.state_id, "x")
        else:
            self.setState(self.state_id, "cross")
        return BlockUpdateResult.SUCCESS