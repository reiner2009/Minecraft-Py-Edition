from net.mcpy.world.block.Block import Block
from net.mcpy.world.block import BlockUpdateResult

class GlassPaneBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.state_id = "direction"
        self.block_state = {self.state_id: "x", "all": ["x", "z"]}
    def onPlace(self, px, py, pz, bx, by, bz, entity, level):
        directions = {"south": "z", "north": "z", "east": "x", "west": "x"}
        self.setState(self.state_id, directions[entity.getFacing()])
        return BlockUpdateResult.SUCCESS
