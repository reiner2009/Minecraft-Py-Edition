from net.mcpy.client.renderer.ShaderCompiler import ShaderCompiler
import net.mcpy.client.GameClient as GameClient
import net.mcpy.game.Hotbar as Hotbar
import net.mcpy.client.renderer.world.block.BlockRenderer as BlockRenderer
from OpenGL.GL import *
import numpy as np
import ctypes
import glm

items=[]

def init():
    global items
    for i in range(9):
        items.append(ItemRenderer(Hotbar.hotbar, i))

def render():
	for item in items:
		item.render()


def getVertices(item):
	vertex_array=[]
	w_width=GameClient.attributes["resolution"][0]
	w_height=GameClient.attributes["resolution"][1]
	aspect = w_height / w_width
	size=0.08
	return BlockRenderer.getVertices(0,0,0,item, None, size, size, size, False)



class ItemRenderer:
    def __init__(self, hotbar, count):
        self.vertex_array = getVertices(hotbar[count])
        self.vertices = np.array(self.vertex_array, dtype=np.float32)
        self.vertex_count = len(self.vertices) // 8
        self.vbo = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_DYNAMIC_DRAW)
        glBindBuffer(GL_ARRAY_BUFFER, 0)
        width= GameClient.attributes["resolution"][0]
        height= GameClient.attributes["resolution"][1]
        aspect=width/height
        self.projection=glm.ortho(-aspect, aspect, -1.0, 1.0, -10.0, 10.0)
        size=0.08
        step_x = 0.1 * (182/22) / 9 * 2 * 0.99
        x = step_x * (count - 4)
        y = size - 1 - size + step_x / 3
        z = 0
        cx = x
        cy = y + size / 2
        cz = z + size / 2
        self.model=glm.mat4(1.0)
        self.model=glm.translate(self.model, glm.vec3(cx,cy,cz))
        self.model=glm.rotate(self.model, glm.radians(30), glm.vec3(1,0,0))
        self.model=glm.rotate(self.model, glm.radians(45), glm.vec3(0,1,0))
        self.model=glm.translate(self.model, glm.vec3(-size/2, -size/2, -size/2))
        self.item_shader = ShaderCompiler(
        "assets/minecraft/shader/item.vert",
        "assets/minecraft/shader/item.frag"
        ).createShaderProgram()
        self.position = glGetAttribLocation(self.item_shader, "position")
        self.aUv = glGetAttribLocation(self.item_shader, "texCoord")
    def render(self):
        previous_shader = glGetIntegerv(GL_CURRENT_PROGRAM)
        glUseProgram(self.item_shader)
        glActiveTexture(GL_TEXTURE0)
        loc_model=glGetUniformLocation(self.item_shader, "model")
        loc_projection=glGetUniformLocation(self.item_shader, "projection")
        loc_texture=glGetUniformLocation(self.item_shader, "texture")
        glUniform1i(loc_texture, 0)
        glUniformMatrix4fv(loc_model, 1, GL_FALSE, glm.value_ptr(self.model))
        glUniformMatrix4fv(loc_projection, 1, GL_FALSE, glm.value_ptr(self.projection))
        self.bind()
        glDrawArrays(GL_TRIANGLES, 0, self.vertex_count)
        glUseProgram(previous_shader)
    def update(self, hotbar):
        self.vertex_array = getVertices(hotbar[count])
        self.new_vertices = np.array(self.vertex_array, dtype=np.float32)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.new_vertices, GL_DYNAMIC_DRAW)
        glBindBuffer(GL_ARRAY_BUFFER, 0)
        self.vertices=self.new_vertices
        self.new_vertices=[]
    def bind(self):
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glVertexAttribPointer(self.position, 3, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(0))
        glEnableVertexAttribArray(self.position)
        glVertexAttribPointer(self.aUv, 2, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(12))
        glEnableVertexAttribArray(self.aUv)
