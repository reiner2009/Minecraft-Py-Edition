from net.mcpy.client.renderer.ShaderCompiler import ShaderCompiler
import net.mcpy.client.renderer.hud.world.InventoryItemRenderer as InventoryItemRenderer
from OpenGL.GL import *
import numpy as np
import ctypes

inventory_shader= None
position = None

def init():
	global inventory_shader, position
	inventory_shader = ShaderCompiler(
		"assets/minecraft/shader/inventory_background.vert",
		"assets/minecraft/shader/inventory_background.frag"
	).createShaderProgram()
	position = glGetAttribLocation(inventory_shader, "position")
	InventoryItemRenderer.init()

class InventoryRenderer:
	def __init__(self):
		self.vertices = np.array([-1, 1, -1, -1, 1, -1, -1, 1, 1, -1, 1, 1], dtype=np.float32)
		self.vertex_count = len(self.vertices) // 2
		self.vbo = glGenBuffers(1)
		glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
		glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_DYNAMIC_DRAW)
		glBindBuffer(GL_ARRAY_BUFFER, 0)
	def render(self):
		previous_shader = glGetIntegerv(GL_CURRENT_PROGRAM)
		glUseProgram(inventory_shader)
		self.bind()
		glDrawArrays(GL_TRIANGLES, 0, self.vertex_count)
		InventoryItemRenderer.render()
		glUseProgram(previous_shader)
	def bind(self):
		glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
		glVertexAttribPointer(position, 2, GL_FLOAT, GL_FALSE, 0, ctypes.c_void_p(0))
		glEnableVertexAttribArray(position)

