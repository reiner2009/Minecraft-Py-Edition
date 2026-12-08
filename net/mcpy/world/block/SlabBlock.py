from net.mcpy.world.block import BlockUpdateResult
from net.mcpy.world.block.Block import Block

class SlabBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.state_id="slab_set"
        self.block_state={self.state_id:"down", "all":["up", "down"]}
    def onPlace(self, px,py,pz,bx,by,bz, entity, level):
        if -90 < entity.pitch < 0:
            self.setState(self.state_id, "down")
        if 0 < entity.pitch < 90:
            self.setState(self.state_id, "up")
        return BlockUpdateResult.SUCCESS
