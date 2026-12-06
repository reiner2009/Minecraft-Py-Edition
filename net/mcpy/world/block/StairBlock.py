from net.mcpy.world.block.Block import Block

class StairBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.state_id="stair_set"
        self.block_state = {self.state_id: "south0", "all": ["north0", "south0", "west0", "east0", "north1", "south1", "west1", "east1"]}
    """def onPlace(self, entity):
        if -90 < entity.get_entity_facing()[1] < 0:
            self.VERTICAL_DIRECTION="1"
        if 0 < entity.get_entity_facing()[1] < 90:
            self.VERTICAL_DIRECTION="0"
        self.STAIR_SET.setStairSet(entity.get_cardinal_direction_facing()+self.VERTICAL_DIRECTION)"""
