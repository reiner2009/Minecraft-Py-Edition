from net.mcpy.world.block.Block import Block

class SlabBlock(Block):
    def __init__(self, id):
        super().__init__(id)
        self.state_id="slab_set"
        self.block_state={self.state_id:"down", "all":["up", "down"]}
    """def onPlace(self, entity):
        if -90 < entity.get_entity_facing()[1] < 0:
            self.VERICAL_POS.setVerticalPos("up")
        if 0 < entity.get_entity_facing()[1] < 90:
            self.VERICAL_POS.setVerticalPos("down")"""
