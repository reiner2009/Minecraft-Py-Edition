from net.mcpy.client.renderer.world.item.ItemModels import models, uv, width, height
import net.mcpy.client.renderer.world.block.BlockModels as BlockModels
from net.mcpy.client.renderer.world.ModelVertexProvider import getNX, getNY, getNZ, getPX, getPY, getPZ

vertices=[]

def getByModel(model, face_arrays, x, y, z, size_x, size_y, size_z):
	if model["type"]=="full_cube":
		for face in range(6):
			texture=model["textures"][face]
			u0=uv[texture][0]/width
			u1=(uv[texture][0]+1)/width
			v0=uv[texture][1]/height
			v1=(uv[texture][1]+1)/height
			for num in face_arrays[face](u0,u1,v0,v1, x_offset=x, y_offset=y, z_offset=z, size_x=size_x, size_y=size_y, size_z=size_z):
				vertices.append(num)
	if model["type"]=="generated":
		texture=model["texture"]
		u0=uv[texture][0]/width
		u1=(uv[texture][0]+1)/width
		v0=uv[texture][1]/height
		v1=(uv[texture][1]+1)/height
		for num in face_arrays[5](u0,u1,v0,v1, x_offset=x, y_offset=y, z_offset=z, size_x=size_x*1.5, size_y=size_y*1.5, size_z=size_z*1.5):
			vertices.append(num)
	if model["type"]=="custom_model":
		for element in model["elements"].values():
			model_custom_uv=element["custom_uv"]
			model_texture_names=element["textures"]
			model_vertices=element["vertices"]
			for face in range(6):
				texture=model_texture_names[face]
				if model_custom_uv[face]==False:
					u0=uv[texture][0]/width
					u1=(uv[texture][0]+1)/width
					v0=uv[texture][1]/height
					v1=(uv[texture][1]+1)/height
				else:
					u0=model_custom_uv[face][0][0]/width
					v0=model_custom_uv[face][0][1]/height
					u1=model_custom_uv[face][1][0]/width
					v1=model_custom_uv[face][1][1]/height
				x0,y0,z0,x1,y1,z1=model_vertices
				for num in face_arrays[face](u0,u1,v0,v1, x0,y0,z0,x1,y1,z1, x, y, z, size_x=size_x, size_y=size_y, size_z=size_z):
					vertices.append(num)
	return vertices

def getVertices(x,y,z, item, size_x=1, size_y=1, size_z=1):
	global vertices
	vertices=[]
	model=models[item.id.getAsString()]
	face_arrays=[getNY, getPY, getNX, getPX, getNZ, getPZ]
	if model["type"]=="block_item":
		return getByModel(BlockModels.models[model["block_model"]], face_arrays, x, y, z, size_x, size_y, size_z)
	return getByModel(model, face_arrays, x, y, z, size_x, size_y, size_z)
