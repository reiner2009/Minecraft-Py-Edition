import net.mcpy.registry.Registry as Registry
import net.mcpy.registry.Registries as Registries
from net.mcpy.resources.Identifier import Identifier
from net.mcpy.world.block.AxisBlock import AxisBlock
from net.mcpy.world.block.Block import Block
from net.mcpy.world.block.CardinalableBlock import CardinalableBlock
from net.mcpy.world.block.DoorBlock import DoorBlock
from net.mcpy.world.block.FenceBlock import FenceBlock
from net.mcpy.world.block.GlassPaneBlock import GlassPaneBlock
from net.mcpy.world.block.OakSapling import OakSapling
from net.mcpy.world.block.StairBlock import StairBlock
from net.mcpy.world.block.SlabBlock import SlabBlock
from net.mcpy.world.block.TntBlock import TntBlock
from net.mcpy.world.block.TrapdoorBlock import TrapdoorBlock
from net.mcpy.world.block.FallingBlock import FallingBlock


def registerBlock(block):
	Registry.register(Registries.BLOCK, block.id, block)
	return block

AIR=registerBlock(Block(Identifier(path="air")))
BEDROCK=registerBlock(Block(Identifier(path="bedrock")))
BLACK_WOOL=registerBlock(Block(Identifier(path="black_wool")))
BLUE_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="blue_stained_glass_block")))
BLUE_WOOL=registerBlock(Block(Identifier(path="blue_wool")))
BRICKS=registerBlock(Block(Identifier(path="bricks")))
BROWN_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="brown_stained_glass_block")))
BROWN_WOOL=registerBlock(Block(Identifier(path="brown_wool")))
COBBLESTONE=registerBlock(Block(Identifier(path="cobblestone")))
COPPER_BLOCK=registerBlock(Block(Identifier(path="copper_block")))
CRAFTING_TABLE=registerBlock(CardinalableBlock(Identifier(path="crafting_table")))
CYAN_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="cyan_stained_glass_block")))
CYAN_WOOL=registerBlock(Block(Identifier(path="cyan_wool")))
DEEPSLATE=registerBlock(AxisBlock(Identifier(path="deepslate")))
DEEPSLATE_BRICKS=registerBlock(Block(Identifier(path="deepslate_bricks")))
DIAMOND_BLOCK=registerBlock(Block(Identifier(path="diamond_block")))
DIRT=registerBlock(Block(Identifier(path="dirt")))
FURNACE=registerBlock(CardinalableBlock(Identifier(path="furnace")))
GLASS_BLOCK=registerBlock(Block(Identifier(path="glass_block")))
GLASS_PANE=registerBlock(GlassPaneBlock(Identifier(path="glass_pane")))
GOLD_BLOCK=registerBlock(Block(Identifier(path="gold_block")))
GRASS_BLOCK=registerBlock(Block(Identifier(path="grass_block")))
GRAVEL=registerBlock(FallingBlock(Identifier(path="gravel")))
GRAY_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="gray_stained_glass_block")))
GRAY_WOOL=registerBlock(Block(Identifier(path="gray_wool")))
GREEN_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="green_stained_glass_block")))
GREEN_WOOL=registerBlock(Block(Identifier(path="green_wool")))
IRON_BLOCK=registerBlock(Block(Identifier(path="iron_block")))
LAPIS_BLOCK=registerBlock(Block(Identifier(path="lapis_block")))
LIGHT_BLUE_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="light_blue_stained_glass_block")))
LIGHT_BLUE_WOOL=registerBlock(Block(Identifier(path="light_blue_wool")))
LIGHT_GRAY_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="light_gray_stained_glass_block")))
LIGHT_GRAY_WOOL=registerBlock(Block(Identifier(path="light_gray_wool")))
LIME_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="lime_stained_glass_block")))
LIME_WOOL=registerBlock(Block(Identifier(path="lime_wool")))
MAGENTA_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="magenta_stained_glass_block")))
MAGENTA_WOOL=registerBlock(Block(Identifier(path="magenta_wool")))
OAK_DOOR=registerBlock(DoorBlock(Identifier(path="oak_door")))
OAK_FENCE=registerBlock(FenceBlock(Identifier(path="oak_fence")))
OAK_LEAVES=registerBlock(Block(Identifier(path="oak_leaves")))
OAK_LOG=registerBlock(AxisBlock(Identifier(path="oak_log")))
OAK_PLANKS=registerBlock(Block(Identifier(path="oak_planks")))
OAK_SAPLING=registerBlock(OakSapling(Identifier(path="oak_sapling")))
OAK_SLAB=registerBlock(SlabBlock(Identifier(path="oak_slab")))
OAK_STAIR=registerBlock(StairBlock(Identifier(path="oak_stair")))
OAK_TRAPDOOR=registerBlock(TrapdoorBlock(Identifier(path="oak_trapdoor")))
OAK_WOOD=registerBlock(Block(Identifier(path="oak_wood")))
ORANGE_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="orange_stained_glass_block")))
ORANGE_WOOL=registerBlock(Block(Identifier(path="orange_wool")))
PINK_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="pink_stained_glass_block")))
PINK_WOOL=registerBlock(Block(Identifier(path="pink_wool")))
POLISHED_DEEPSLATE=registerBlock(Block(Identifier(path="polished_deepslate")))
PURPLE_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="purple_stained_glass_block")))
PURPLE_WOOL=registerBlock(Block(Identifier(path="purple_wool")))
RED_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="red_stained_glass_block")))
RED_WOOL=registerBlock(Block(Identifier(path="red_wool")))
SAND=registerBlock(FallingBlock(Identifier(path="sand")))
SMOOTH_STONE=registerBlock(Block(Identifier(path="smooth_stone")))
STONE=registerBlock(Block(Identifier(path="stone")))
STONE_BRICKS=registerBlock(Block(Identifier(path="stone_bricks")))
TNT=registerBlock(TntBlock(Identifier(path="tnt")))
VOID=registerBlock(Block(Identifier(path="void")))
WHITE_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="white_stained_glass_block")))
WHITE_WOOL=registerBlock(Block(Identifier(path="white_wool")))
YELLOW_STAINED_GLASS_BLOCK=registerBlock(Block(Identifier(path="yellow_stained_glass_block")))
YELLOW_WOOL=registerBlock(Block(Identifier(path="yellow_wool")))

	
