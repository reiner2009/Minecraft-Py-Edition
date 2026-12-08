import net.mcpy.registry.Registries as Registries
import net.mcpy.registry.Registry as Registry
from net.mcpy.resources.Identifier import Identifier


def registerGameState(game_state, id):
	Registry.register(Registries.GAME_STATE, id, game_state)
	return game_state

INVENTORY_OPEN=registerGameState(bool(False), Identifier(path="inventory_open"))
WORLD_INTERACTION_BLOCKED=registerGameState(bool(False), Identifier(path="world_interaction_blocked"))
HUD_VISIBLE=registerGameState(bool(True), Identifier(path="hud_visible"))

def trigger():
	pass