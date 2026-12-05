import net.mcpy.registry.Registry as Registry
import net.mcpy.registry.Registries as Registries
from net.mcpy.resources.Identifier import Identifier
from net.mcpy.world.item.BlockItem import BlockItem
from net.mcpy.world.item.Item import Item
import net.mcpy.world.block.Blocks as Blocks

def registerItem(item):
	Registry.register(Registries.ITEM, item.id, item)
	return item


BEDROCK = registerItem(BlockItem(Identifier(path="bedrock"), Blocks.BEDROCK))
BLUE_STAINED_GLASS_BLOCK = registerItem(BlockItem(Identifier(path="blue_stained_glass_block"), Blocks.BLUE_STAINED_GLASS_BLOCK))
CRAFTING_TABLE=registerItem(BlockItem(Identifier(path="crafting_table"), Blocks.CRAFTING_TABLE))
CYAN_WOOL=registerItem(BlockItem(Identifier(path="cyan_wool"), Blocks.CYAN_WOOL))
DEPPSLATE = registerItem(BlockItem(Identifier(path="deepslate"), Blocks.DEPPSLATE))
DIRT = registerItem(BlockItem(Identifier(path="dirt"), Blocks.DIRT))
FURNACE = registerItem(BlockItem(Identifier(path="furnace"), Blocks.FURNACE))
GLASS_PANE = registerItem(BlockItem(Identifier(path="glass_pane"), Blocks.GLASS_PANE))
GLASS_BLOCK = registerItem(BlockItem(Identifier(path="glass_block"), Blocks.GLASS_BLOCK))
GRASS_BLOCK = registerItem(BlockItem(Identifier(path="grass_block"), Blocks.GRASS_BLOCK))
OAK_DOOR=registerItem(BlockItem(Identifier(path="oak_door"), Blocks.OAK_DOOR))
OAK_FENCE=registerItem(BlockItem(Identifier(path="oak_fence"), Blocks.OAK_FENCE))
OAK_LEAVES = registerItem(BlockItem(Identifier(path="oak_leaves"), Blocks.OAK_LEAVES))
OAK_LOG = registerItem(BlockItem(Identifier(path="oak_log"), Blocks.OAK_LOG))
OAK_PLANKS = registerItem(BlockItem(Identifier(path="oak_planks"), Blocks.OAK_PLANKS))
STONE = registerItem(BlockItem(Identifier(path="stone"), Blocks.STONE))
STONE_BRICKS = registerItem(BlockItem(Identifier(path="stone_bricks"), Blocks.STONE_BRICKS))
SWORD=registerItem(Item(Identifier(path="sword")))

def trigger():
	pass
