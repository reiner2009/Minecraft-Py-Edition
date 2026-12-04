from net.mcpy.world.block import Blocks
from net.mcpy.world.block.Block import Block

class DoorBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.up_nighbour=None
        self.down_nighbour=None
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
        self.x, self.y, self.z=self.pos
        self.up_nighbour = self.x, self.y + 1, self.z
        self.down_nighbour = self.x, self.y - 1, self.z
        print(level.getBlock(*self.up_nighbour).id.getAsString())
        if level.getBlock(*self.up_nighbour)==Blocks.AIR:
            level.setBlock(*self.up_nighbour, Blocks.OAK_DOOR)
            self.up_part=level.getBlock(*self.up_nighbour)
            self.up_part.setState(self.up_part.state_id, self.getState()[:-1]+"1")
            self.up_part.VERTICAL_DIRECTION="1"
        else:
            level.setBlock(self.x, self.y, self.z, Blocks.AIR)
    """def onBreak(self):
        if get_block(*self.up_nighbour)=="oak_door":
            if get_block_data(*self.up_nighbour).getVerticalDirection()=="1":
                set_block(*self.up_nighbour, "air")
        if get_block(*self.down_nighbour) == "oak_door":
            if get_block_data(*self.down_nighbour).getVerticalDirection()=="0":
                set_block(*self.down_nighbour, "air")"""
    def placeableBlockDuringInteraction(self):
        return False
    """def interact(self):
        self.up_nighbour = self.MAP_POSITION[0], self.MAP_POSITION[1] + 1, self.MAP_POSITION[2]
        self.down_nighbour = self.MAP_POSITION[0], self.MAP_POSITION[1] - 1, self.MAP_POSITION[2]
        if self.STATE=="closed":
            self.STATE="open"
            self.DIRECTION.setDirection(self.opening_keys[self.DIRECTION.getDirection()[:-1]]+self.VERTICAL_DIRECTION)
            if self.VERTICAL_DIRECTION=="0":
                get_block_data(*self.up_nighbour).setProperty(self.DIRECTION.getDirection()[:-1]+"1")
                get_block_data(*self.up_nighbour).setState(self.STATE)
            elif self.VERTICAL_DIRECTION=="1":
                get_block_data(*self.down_nighbour).setProperty(self.DIRECTION.getDirection()[:-1]+"0")
                get_block_data(*self.down_nighbour).setState(self.STATE)
            play_block_sound("oak_door_open", block_sound_volume)
        elif self.STATE=="open":
            self.STATE="closed"
            self.DIRECTION.setDirection(self.closing_keys[self.DIRECTION.getDirection()[:-1]]+self.VERTICAL_DIRECTION)
            if self.VERTICAL_DIRECTION=="0":
                get_block_data(*self.up_nighbour).setProperty(self.DIRECTION.getDirection()[:-1]+"1")
                get_block_data(*self.up_nighbour).setState(self.STATE)
            elif self.VERTICAL_DIRECTION=="1":
                get_block_data(*self.down_nighbour).setProperty(self.DIRECTION.getDirection()[:-1]+"0")
                get_block_data(*self.down_nighbour).setState(self.STATE)"""
