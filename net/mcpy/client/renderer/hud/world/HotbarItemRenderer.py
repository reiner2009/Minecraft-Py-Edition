from net.mcpy.client.renderer.ShaderCompiler import ShaderCompiler
from net.mcpy.client import GameClient
from net.mcpy.game import Hotbar
from net.mcpy.client.renderer.world.item import ItemVertexProvider
from net.mcpy.client.renderer.world.item.ItemModels import models
from OpenGL.GL import *
import numpy as np
import ctypes
import glm


item_renderers=[]
item_shader=None

def init():
    global item_renderers, item_shader
    item_shader = ShaderCompiler(
        "assets/minecraft/shader/item.vert",
        "assets/minecraft/shader/item.frag"
    ).createShaderProgram()
    for i in range(9):
        item_renderers.append(HotbarItemRenderer(Hotbar.hotbar, i))

def render():
	for item in item_renderers:
		item.render()

def update(count, item):
    Hotbar.hotbar[count]=item
    item_renderers[count].update(Hotbar.hotbar, count)

def getVertices(item):
	size=0.08
	return ItemVertexProvider.getVertices(0,0,0,item, size, size, size)

class HotbarItemRenderer:
    def __init__(self, hotbar, count):
        self.vertex_array = getVertices(hotbar[count])
        self.vertices = np.array(self.vertex_array, dtype=np.float32)
        self.vertex_count = len(self.vertices) // 8
        self.vbo = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_STATIC_DRAW)
        glBindBuffer(GL_ARRAY_BUFFER, 0)
        width= GameClient.attributes["resolution"][0]
        height= GameClient.attributes["resolution"][1]
        aspect=width/height
        self.projection=glm.ortho(-aspect, aspect, -1.0, 1.0, -10.0, 10.0)
        self.transform(hotbar, count)
        self.position = glGetAttribLocation(item_shader, "position")
        self.aUv = glGetAttribLocation(item_shader, "texCoord")
    def render(self):
        previous_shader = glGetIntegerv(GL_CURRENT_PROGRAM)
        glUseProgram(item_shader)
        glActiveTexture(GL_TEXTURE0)
        loc_model=glGetUniformLocation(item_shader, "model")
        loc_projection=glGetUniformLocation(item_shader, "projection")
        loc_texture=glGetUniformLocation(item_shader, "texture")
        glUniform1i(loc_texture, 0)
        glUniformMatrix4fv(loc_model, 1, GL_FALSE, glm.value_ptr(self.model))
        glUniformMatrix4fv(loc_projection, 1, GL_FALSE, glm.value_ptr(self.projection))
        self.bind()
        glDrawArrays(GL_TRIANGLES, 0, self.vertex_count)
        glUseProgram(previous_shader)
    def update(self, hotbar, count):
        self.vertex_array = getVertices(hotbar[count])
        self.vertices = np.array(self.vertex_array, dtype=np.float32)
        self.vertex_count = len(self.vertices) // 8
        self.new_vertices = np.array(self.vertex_array, dtype=np.float32)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.new_vertices.nbytes, self.new_vertices, GL_DYNAMIC_DRAW)
        self.vertices=self.new_vertices
        self.new_vertices=[]
        glBindBuffer(GL_ARRAY_BUFFER, 0)
        self.transform(hotbar, count)
    def bind(self):
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glVertexAttribPointer(self.position, 3, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(0))
        glEnableVertexAttribArray(self.position)
        glVertexAttribPointer(self.aUv, 2, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(12))
        glEnableVertexAttribArray(self.aUv)
    def transform(self, hotbar, count):
        size = 0.08
        step_x = 0.1 * (182 / 22) / 9 * 2 * 0.99
        x = step_x * (count - 4)
        y = size - 1 - size + step_x / 3
        z = 0
        cx = x
        cy = y + size / 2
        cz = z + size / 2
        self.model = glm.mat4(1.0)
        if models[hotbar[count].id.getAsString()]["type"] != "generated":
            self.model = glm.translate(self.model, glm.vec3(cx, cy, cz))
            self.model = glm.rotate(self.model, glm.radians(30), glm.vec3(1, 0, 0))
            self.model = glm.rotate(self.model, glm.radians(45), glm.vec3(0, 1, 0))
            self.model = glm.translate(self.model, glm.vec3(-size / 2, -size / 2, -size / 2))
        else:
            self.model = glm.translate(self.model, glm.vec3(cx - size / 1.5, cy - size / 1.5, cz))
