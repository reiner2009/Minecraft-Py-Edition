from net.mcpy.world.block.Block import Block
from net.mcpy.world.block import BlockUpdateResult

class StairBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.state_id="trapdoor_set"
        self.block_state = {self.state_id: "down", "all": ["north0", "south0", "east0", "west0","north1", "south1", "east1", "west1"]}
    def onPlace(self, px,py,pz,bx,by,bz, entity, level):
        if -90 < entity.pitch < 0:
            self.setState(self.state_id, entity.getFacing()+"0")
        if 0 < entity.pitch < 90:
            self.setState(self.state_id, entity.getFacing()+"1")
        return BlockUpdateResult.SUCCESS
