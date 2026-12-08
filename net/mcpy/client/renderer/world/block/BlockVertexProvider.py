import net.mcpy.world.block.Blocks as Blocks
from net.mcpy.client.renderer.world.block.BlockModels import models, uv, width, height
from net.mcpy.client.renderer.world.ModelVertexProvider import getNX, getNY, getNZ, getPX, getPY, getPZ
import json
import net.mcpy.resources.FileLoader as FileLoader

render_data = json.load(open(FileLoader.getFromModOrFrozen("assets/minecraft/render/render_data.json")))

vertices=[]

def checkCulling(data, neighbor, level):
	if data==True:
		return True
	if isinstance(data, list):
		if level.getBlock(*neighbor).id.getAsString()+level.getBlock(*neighbor).getState() in data:
			return False
		else:
			return True
	else:
		return False

uv0, uv1, uv2, uv3=None, None, None, None


def getVertices(x,y,z, block, level, size_x=1, size_y=1, size_z=1, culling=True):
	global vertices, uv0, uv1, uv2, uv3
	vertices=[]
	model=models[block.id.getAsString()+block.getState()]
	face_arrays=[getNY, getPY, getNX, getPX, getNZ, getPZ]
	neighbors=[(x,y-1,z),(x,y+1,z),(x-1,y,z),(x+1,y,z),(x,y,z-1),(x,y,z+1)]
	if model["type"]=="full_cube":
		for face in range(6):
			if (getattr(level, "getBlock", lambda *args, **kwargs: Blocks.AIR)(*neighbors[face]).id.getAsString() in render_data["cutout"] or (level.getBlock(*neighbors[face]).id.getAsString() in render_data["translucent"])) or not culling:
				texture=model["textures"][face]
				u0=uv[texture][0]/width
				u1=(uv[texture][0]+1)/width
				v0=uv[texture][1]/height
				v1=(uv[texture][1]+1)/height
				uv0 = (u0, v0)
				uv1 = (u0, v1)
				uv2 = (u1, v1)
				uv3 = (u1, v0)
				for num in face_arrays[face](uv0, uv1, uv2, uv3, x_offset=x, y_offset=y, z_offset=z, size_x=size_x, size_y=size_y, size_z=size_z):
					vertices.append(num)
	else:
		for element in model["elements"].values():
			model_custom_uv=element["custom_uv"]
			model_texture_names=element["textures"]
			model_vertices=element["vertices"]
			not_cullable=element["not_cullable"]
			for face in range(6):
				if (getattr(level, "getBlock", lambda *args, **kwargs: Blocks.AIR)(*neighbors[face]).id.getAsString() in render_data["cutout"] or (level.getBlock(*neighbors[face]).id.getAsString() in render_data["translucent"] and block.id.getAsString() not in render_data["translucent"])) or not culling or checkCulling(not_cullable[face], neighbors[face], level):
					texture = model_texture_names[face]
					u0 = uv[texture][0] / width
					u1 = (uv[texture][0] + 1) / width
					v0 = uv[texture][1] / height
					v1 = (uv[texture][1] + 1) / height
					uv0 = (u0 / width, v0 / height)
					uv1 = (u0 / width, v1 / height)
					uv2 = (u1 / width, v1 / height)
					uv3 = (u1 / width, v0 / height)
					if model_custom_uv[face]:
						uv0 = (model_custom_uv[face][0][0] / width + u0, model_custom_uv[face][0][1] / height + v0)
						uv1 = (model_custom_uv[face][1][0] / width + u0, model_custom_uv[face][1][1] / height + v0)
						uv2 = (model_custom_uv[face][2][0] / width + u0, model_custom_uv[face][2][1] / height + v0)
						uv3 = (model_custom_uv[face][3][0] / width + u0, model_custom_uv[face][3][1] / height + v0)
					x0,y0,z0,x1,y1,z1=model_vertices
					for num in face_arrays[face](uv0, uv1, uv2, uv3, x0,y0,z0,x1,y1,z1, x, y, z, size_x=size_x, size_y=size_y, size_z=size_z):
						vertices.append(num)
	return vertices
