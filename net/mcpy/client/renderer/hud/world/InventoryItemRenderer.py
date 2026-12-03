from net.mcpy.client.renderer.ShaderCompiler import ShaderCompiler
import net.mcpy.client.GameClient as GameClient
import net.mcpy.game.Inventory as Inventory
import net.mcpy.client.renderer.world.item.ItemVertexProvider as ItemVertexProvider
from net.mcpy.client.renderer.world.item.ItemModels import models
from OpenGL.GL import *
import numpy as np
import ctypes
import glm

item_renderers=[]
item_shader=None
items={}


def init():
    global item_renderers, item_shader
    item_shader = ShaderCompiler(
        "assets/minecraft/shader/item.vert",
        "assets/minecraft/shader/item.frag"
    ).createShaderProgram()
    for i in range(len(Inventory.inventory)):
        item_renderers.append(InventoryItemRenderer(Inventory.inventory, i))

def render():
	for item in item_renderers:
		item.render()


def getVertices(item):
	size=0.08
	return ItemVertexProvider.getVertices(0,0,0,item, size, size, size)

def addPos(x0, y0, x1, y1, item):
    width, height = GameClient.attributes["resolution"]
    aspect=width/height
    x0 = (x0 + aspect) / (2 * aspect) * width
    x1 = (x1 + aspect) / (2 * aspect) * width
    y0 = (1 - y0) / 2 * height
    y1 = (1 - y1) / 2 * height
    items[(x0, y0, x1, y1)] = item

def getItemAtPos(x, y):
    for (x0, y0, x1, y1), item in items.items():
        if min(x0, x1) <= x <= max(x0, x1) and min(y0, y1) <= y <= max(y0, y1):
            return item
    return None

class InventoryItemRenderer:
    def __init__(self, inventory, count):
        self.vertex_array = getVertices(inventory[count])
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
        size=0.08
        step_x = 0.1 * (182/22) / 9 * 2 * 0.99
        step_y=step_x
        row=count // 17
        column=count % 17
        x = step_x * (column - 8)
        y = size - 0.9 + step_x / 3 + step_y*row
        z = 0
        cx = x
        cy = y + size / 2
        cz = z + size / 2
        self.model=glm.mat4(1.0)
        self.model=glm.translate(self.model, glm.vec3(cx,cy,cz))
        if models[inventory[count].id.getAsString()]["type"]!="generated":
            self.model=glm.rotate(self.model, glm.radians(30), glm.vec3(1,0,0))
            self.model=glm.rotate(self.model, glm.radians(45), glm.vec3(0,1,0))
            self.model=glm.translate(self.model, glm.vec3(-size/2, -size/2, -size/2))
        else:
            self.model=glm.translate(self.model, glm.vec3(-size+size/4, -size+size/4, -size))
        addPos(cx-size, cy-size, cx+size, cy+size, inventory[count])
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
    def bind(self):
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glVertexAttribPointer(self.position, 3, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(0))
        glEnableVertexAttribArray(self.position)
        glVertexAttribPointer(self.aUv, 2, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(12))
        glEnableVertexAttribArray(self.aUv)
