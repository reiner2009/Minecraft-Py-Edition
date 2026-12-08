import glfw
import glm
import net.mcpy.client.GameClient as GameClient
import net.mcpy.game.GameTickThread as GameTickThread
import net.mcpy.game.Minecraft as Minecraft
import net.mcpy.world.block.Blocks as Blocks
import net.mcpy.client.renderer.world.WorldRenderer as WorldRenderer
from net.mcpy.client.renderer.hud.world import InventoryItemRenderer
from net.mcpy.game.Hotbar import hotbar
from net.mcpy.world.item.Item import Item
from net.mcpy.world.item.ItemUseContext import ItemUseContext
import net.mcpy.game.GameStates as GameStates
import net.mcpy.client.renderer.hud.world.HotbarItemRenderer as HotbarItemRenderer


def sin(i):
	return glm.sin(glm.radians(i))

def cos(i):
	return glm.cos(glm.radians(i))

w_pressed=False
a_pressed=False
s_pressed=False
d_pressed=False
space_pressed=False
left_shift_pressed=False
ctrl_pressed=False
move_x=0
move_y=0
move_z=0
first_mouse=True
sensity=0.1
speed=0.1
last_x=None
last_y=None
hotbar_selection_count=0

def registerCallbacks():
	glfw.set_mouse_button_callback(GameClient.attributes["window"], playerUseMouse)
	glfw.set_scroll_callback(GameClient.attributes["window"], scrollCallback)
	glfw.set_key_callback(GameClient.attributes["window"], keyCallback)
	
def playerUseMouse(window, button, action, mods):
	if not GameStates.WORLD_INTERACTION_BLOCKED:
		if button == glfw.MOUSE_BUTTON_RIGHT and action == glfw.PRESS:
			px,py,pz,bx,by,bz=GameClient.attributes["local_player"].getTrackedPos(Minecraft.level)
			hotbar[hotbar_selection_count % 9].create().use(ItemUseContext((bx, by, bz), (px, py, pz), Minecraft.level, GameClient.attributes["local_player"]))
		if button == glfw.MOUSE_BUTTON_LEFT and action == glfw.PRESS:
			px,py,pz,bx,by,bz=GameClient.attributes["local_player"].getTrackedPos(Minecraft.level)
			pos=bx, by, bz
			neighbors = [(bx - 1, by, bz), (bx + 1, by, bz),
			             (bx, by - 1, bz), (bx, by + 1, bz),
			             (bx, by, bz - 1), (bx, by, bz + 1)]
			if Minecraft.level.getBlock(*pos)!=Blocks.AIR and Minecraft.level.getBlock(*pos)!=Blocks.VOID:
				Minecraft.level.getBlock(*pos).onBreak(Minecraft.level)
				Minecraft.level.setBlock(*pos, Blocks.AIR)
				for x, y, z in neighbors:
					Minecraft.level.update(x, y, z)
				with Minecraft.level.lock:
					Minecraft.level.dirty=True
				GameTickThread.client_tick_event.set()
	if GameStates.INVENTORY_OPEN:
		if button==glfw.MOUSE_BUTTON_LEFT and action==glfw.PRESS:
			x, y = glfw.get_cursor_pos(window)
			item=InventoryItemRenderer.getItemAtPos(x,y)
			if isinstance(item, Item):
				HotbarItemRenderer.update(hotbar_selection_count % 9, item)

def scrollCallback(window, x_offset, y_offset):
	global hotbar_selection_count
	if y_offset>0:
		hotbar_selection_count-=1
	if y_offset<0:
		hotbar_selection_count+=1
	WorldRenderer.hud_renderer.update(hotbar_selection_count)

def keyCallback(window, key, scancode, action, mods):
	global hotbar_selection_count
	if glfw.KEY_1 <= key <= glfw.KEY_9 and action == glfw.PRESS:
		number = key - glfw.KEY_0
		hotbar_selection_count=number-1
		WorldRenderer.hud_renderer.update(hotbar_selection_count)
	if key==glfw.KEY_E and action==glfw.PRESS:
		GameStates.INVENTORY_OPEN=not GameStates.INVENTORY_OPEN
		GameStates.WORLD_INTERACTION_BLOCKED = GameStates.INVENTORY_OPEN
	if GameStates.WORLD_INTERACTION_BLOCKED:
		if key==glfw.KEY_ESCAPE and action==glfw.PRESS:
			GameStates.WORLD_INTERACTION_BLOCKED=False
			GameStates.INVENTORY_OPEN=False
	if key==glfw.KEY_F1 and action==glfw.PRESS:
		GameStates.HUD_VISIBLE= not GameStates.HUD_VISIBLE

def handleInput():
	global w_pressed, a_pressed, s_pressed, d_pressed, space_pressed, left_shift_pressed, ctrl_pressed, first_mouse, last_x, last_y
	window = GameClient.attributes["window"]
	if not GameStates.WORLD_INTERACTION_BLOCKED:
		player = GameClient.attributes["local_player"]
		mouse_x, mouse_y = glfw.get_cursor_pos(window)
		if first_mouse:
			last_x = mouse_x
			last_y = mouse_y
			first_mouse = False
		delta_x = mouse_x - last_x
		delta_y = last_y - mouse_y
		last_x = mouse_x
		last_y = mouse_y
		player.yaw += -delta_x * sensity
		player.pitch += delta_y * sensity
		player.pitch = max(-89.0, min(89.0, player.pitch))
		w_pressed = glfw.get_key(window, glfw.KEY_W) == glfw.PRESS
		s_pressed = glfw.get_key(window, glfw.KEY_S) == glfw.PRESS
		a_pressed = glfw.get_key(window, glfw.KEY_A) == glfw.PRESS
		d_pressed = glfw.get_key(window, glfw.KEY_D) == glfw.PRESS
		space_pressed = glfw.get_key(window, glfw.KEY_SPACE) == glfw.PRESS
		left_shift_pressed = glfw.get_key(window, glfw.KEY_LEFT_SHIFT) == glfw.PRESS
		ctrl_pressed = glfw.get_key(window, glfw.KEY_LEFT_CONTROL) == glfw.PRESS
		glfw.set_input_mode(window, glfw.CURSOR, glfw.CURSOR_DISABLED)
	else:
		glfw.set_input_mode(window, glfw.CURSOR, glfw.CURSOR_NORMAL)
	
def tickPlayerMovement():
	if not GameStates.WORLD_INTERACTION_BLOCKED:
		move_x=0
		move_y=0
		move_z=0
		speed=0.1
		yaw=GameClient.attributes["local_player"].yaw
		if ctrl_pressed:
			speed=0.2
		if w_pressed:
			move_x+=sin(yaw)*speed
			move_z+=cos(yaw)*speed
		if s_pressed:
			move_x-=sin(yaw)*speed
			move_z-=cos(yaw)*speed
		if a_pressed:
			move_x+=sin(yaw+90)*speed
			move_z+=cos(yaw+90)*speed
		if d_pressed:
			move_x+=sin(yaw-90)*speed
			move_z+=cos(yaw-90)*speed
		if space_pressed:
			move_y=speed
		if left_shift_pressed:
			move_y=-speed
		GameClient.attributes["local_player"].setDeltaMovement(move_x, move_y, move_z)
		GameClient.attributes["local_player"].move()
