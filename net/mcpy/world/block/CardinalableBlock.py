from net.mcpy.world.block.Block import Block
from net.mcpy.world.block import BlockUpdateResult

class CardinalableBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.state_id = "facing"
        self.block_state = {"facing": "south", "all": ["north", "west", "south", "east"]}
    def onPlace(self, px,py,pz,bx,by,bz, entity, level):
        inverted_facing={"south":"north", "north":"south", "east":"west", "west":"east"}
        self.setState(self.state_id, inverted_facing[entity.getFacing()])
        return BlockUpdateResult.SUCCESS
