from net.mcpy.world.block.Block import Block
from net.mcpy.world.block import BlockUpdateResult
from net.mcpy.world.generator.Tree import Tree
import random

class OakSapling(Block):
    def __init__(self, id):
        super().__init__(id)
    def onPlace(self, px,py,pz,bx,by,bz, entity, level):
        tree=Tree(random.Random(random.randint(0, 2**63)))
        tree.place(level, *self.pos)
        return BlockUpdateResult.SUCCESS
