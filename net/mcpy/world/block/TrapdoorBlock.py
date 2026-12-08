from net.mcpy.world import InteractionResult
from net.mcpy.world.block import BlockUpdateResult
from net.mcpy.world.block.Block import Block

class TrapdoorBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.FACING="south"
        self.VERTICAL_DIRECTION="down"
        self.state_id="trapdoor_set"
        self.block_state = {self.state_id: "down", "all": ["down", "up", "north", "south", "east", "west"]}
    def onPlace(self, px,py,pz,bx,by,bz, entity, level):
        if -90 < entity.pitch < 0:
            self.setState(self.state_id, "down")
            self.VERTICAL_DIRECTION="down"
        if 0 < entity.pitch < 90:
            self.setState(self.state_id, "up")
            self.VERTICAL_DIRECTION="up"
        self.FACING=entity.getFacing()
        return BlockUpdateResult.SUCCESS
    def interact(self, level):
        if self.getState()=="up" or self.getState()=="down":
            inverted_facing = {"south": "north", "north": "south", "east": "west", "west": "east"}
            level.setBlockState(*self.pos, self.state_id, inverted_facing[self.FACING])
        else:
            level.setBlockState(*self.pos, self.state_id, self.VERTICAL_DIRECTION)
        return InteractionResult.SUCCESS
    def placeableBlockDuringInteraction(self):
        return False
