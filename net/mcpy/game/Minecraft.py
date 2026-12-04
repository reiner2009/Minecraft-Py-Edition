import net.mcpy.game.GameTickThread as GameTickThread
from net.mcpy.world.generator.WorldGenerator import generateWorld
import net.mcpy.world.generator.Features as Features
import net.mcpy.world.item.Items as Items
import net.mcpy.world.block.Blocks as Blocks
import random

seed=random.randint(-(2**63), (2**63) - 1)

level=generateWorld(seed)
print(level.chunks)

def init():
	GameTickThread.tick_thread.start()
	Blocks.trigger()
	Items.trigger()
	Features.trigger()
