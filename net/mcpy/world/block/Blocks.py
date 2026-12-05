import net.mcpy.registry.Registry as Registry
import net.mcpy.registry.Registries as Registries
from net.mcpy.resources.Identifier import Identifier
from net.mcpy.world.block.AxisBlock import AxisBlock
from net.mcpy.world.block.Block import Block
from net.mcpy.world.block.CardinalableBlock import CardinalableBlock
from net.mcpy.world.block.DoorBlock import DoorBlock
from net.mcpy.world.block.FenceBlock import FenceBlock
from net.mcpy.world.block.GlassPaneBlock import GlassPaneBlock


def registerBlock(block):
	Registry.register(Registries.BLOCK, block.id, block)
	return block

AIR=registerBlock(Block(Identifier(path="air")))
BEDROCK=registerBlock(Block(Identifier(path="bedrock")))
CRAFTING_TABLE=registerBlock(CardinalableBlock(Identifier(path="crafting_table")))
CYAN_WOOL=registerBlock(Block(Identifier(path="cyan_wool")))
DEPPSLATE=registerBlock(AxisBlock(Identifier(path="deepslate")))
FURNACE=registerBlock(CardinalableBlock(Identifier(path="furnace")))
GLASS_PANE=registerBlock(GlassPaneBlock(Identifier(path="glass_pane")))
STONE=registerBlock(Block(Identifier(path="stone")))
DIRT=registerBlock(Block(Identifier(path="dirt")))
GRASS_BLOCK=registerBlock(Block(Identifier(path="grass_block")))
OAK_DOOR=registerBlock(DoorBlock(Identifier(path="oak_door")))
OAK_FENCE=registerBlock(FenceBlock(Identifier(path="oak_fence")))
OAK_LEAVES=registerBlock(Block(Identifier(path="oak_leaves")))
OAK_LOG=registerBlock(AxisBlock(Identifier(path="oak_log")))
BLUE_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="blue_stained_glass_block")))
STONE_BRICKS=registerBlock(Block(Identifier(path="stone_bricks")))
GLASS_BLOCK=registerBlock(Block(Identifier(path="glass_block")))
OAK_PLANKS=registerBlock(Block(Identifier(path="oak_planks")))
VOID=registerBlock(Block(Identifier(path="void")))

def trigger():
	pass

	
