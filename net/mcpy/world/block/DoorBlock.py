from net.mcpy.world.block import Blocks
from net.mcpy.world.block.Block import Block
from net.mcpy.world.block import BlockUpdateResult
from net.mcpy.world import InteractionResult

class DoorBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.up_neighbour=None
        self.down_neighbour=None
        self.STATE="closed"
        self.state_id = "door_state"
        self.block_state = {self.state_id: "south0", "all": ["north0", "south0", "west0", "east0", "north1", "south1", "west1", "east1"]}
        self.VERTICAL_DIRECTION="0"
        self.opening_keys={
            "east":"south",
            "south":"west",
            "west":"north",
            "north":"east"
        }
        self.closing_keys={
            "south":"east",
            "west":"south",
            "north":"west",
            "east":"north"
        }
    def onPlace(self, px,py,pz,bx,by,bz, entity, level):
        self.setState(self.state_id, entity.getFacing()+"0")
        self.x, self.y, self.z=self.pos
        self.up_neighbour = self.x, self.y + 1, self.z
        self.down_neighbour = self.x, self.y - 1, self.z
        if level.getBlock(*self.up_neighbour)==Blocks.AIR:
            level.setBlock(*self.up_neighbour, Blocks.OAK_DOOR)
            self.up_part=level.getBlock(*self.up_neighbour)
            self.up_part.setState(self.up_part.state_id, self.getState()[:-1]+"1")
            self.up_part.VERTICAL_DIRECTION="1"
            self.up_part.up_neighbour=self.x, self.y + 2, self.z
            self.up_part.down_neighbour=self.pos
        else:
            return BlockUpdateResult.FAIL
        return BlockUpdateResult.SUCCESS
    def onBreak(self, level):
        if level.getBlock(*self.up_neighbour)==Blocks.OAK_DOOR:
            if level.getBlock(*self.up_neighbour).VERTICAL_DIRECTION=="1":
                level.setBlock(*self.up_neighbour, Blocks.AIR)
        if level.getBlock(*self.down_neighbour) == Blocks.OAK_DOOR:
            if level.getBlock(*self.down_neighbour).VERTICAL_DIRECTION=="0":
                level.setBlock(*self.down_neighbour, Blocks.AIR)
    def placeableBlockDuringInteraction(self):
        return False
    def interact(self, level):
        if self.STATE=="closed":
            self.STATE="open"
            level.setBlockState(*self.pos, self.state_id, self.opening_keys[self.getState()[:-1]]+self.VERTICAL_DIRECTION)
            if self.VERTICAL_DIRECTION=="0":
                level.setBlockState(*self.up_neighbour, self.state_id, self.getState()[:-1]+"1")
                level.getBlock(*self.up_neighbour).STATE="open"
            elif self.VERTICAL_DIRECTION=="1":
                level.setBlockState(*self.down_neighbour, self.state_id, self.getState()[:-1]+"0")
                level.getBlock(*self.down_neighbour).STATE="open"
        elif self.STATE=="open":
            self.STATE="closed"
            level.setBlockState(*self.pos, self.state_id, self.closing_keys[self.getState()[:-1]]+self.VERTICAL_DIRECTION)
            if self.VERTICAL_DIRECTION=="0":
                level.setBlockState(*self.up_neighbour, self.state_id, self.getState()[:-1]+"1")
                level.getBlock(*self.up_neighbour).STATE="closed"
            elif self.VERTICAL_DIRECTION=="1":
                level.setBlockState(*self.down_neighbour, self.state_id, self.getState()[:-1]+"0")
                level.getBlock(*self.down_neighbour).STATE="closed"
        return InteractionResult.SUCCESS
