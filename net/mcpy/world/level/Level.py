from net.mcpy.world.chunk.Chunk import Chunk
from net.mcpy.world.block import Blocks
from net.mcpy.world.block import BlockUpdateResult
import threading
import math

class Level:
	def __init__(self):
		self.chunks={}
		self.chunksxz={}
		self.lock=threading.Lock()
	def setBlock(self,x,y,z,block, update=True):
		with self.lock:
			chunk_x, chunk_y, chunk_z=Chunk.parseBlockPos(x,y,z)
			local_x=x % 8
			local_y=y % 16
			local_z=z % 8
			chunk_key=(chunk_x, chunk_y, chunk_z)
			if chunk_key not in self.chunks:
				self.chunks[chunk_key]=Chunk(chunk_x, chunk_y, chunk_z)
				self.chunksxz[(chunk_x, chunk_z)]=1
			self.chunks[chunk_key].setBlock(local_x, local_y, local_z, x, y, z, block, update)
			if update:
				self.updateNeighbourChunk(chunk_x, chunk_y, chunk_z, local_x, local_y, local_z)
	def getBlock(self,x,y,z):
		chunk_x, chunk_y, chunk_z=Chunk.parseBlockPos(x,y,z)
		local_x=x % 8
		local_y=y % 16
		local_z=z % 8
		chunk=self.chunks.get((chunk_x, chunk_y, chunk_z))
		if chunk is None and self.chunksxz.get((chunk_x, chunk_z), None)==None:
			return Blocks.VOID.create(x, y, z)
		if chunk is None and self.chunksxz.get((chunk_x, chunk_z), None)==1:
			return Blocks.AIR.create(x,y,z)
		return chunk.getBlock(local_x, local_y, local_z, x, y, z)
	def updateNeighbourChunk(self, chunk_x, chunk_y, chunk_z, local_x, local_y, local_z):
		if local_x==0:
			try:
				self.chunks[(chunk_x - 1, chunk_y, chunk_z)].dirty=True
			except KeyError:
				pass
		if local_x==7:
			try:
				self.chunks[(chunk_x + 1, chunk_y, chunk_z)].dirty=True
			except KeyError:
				pass
		if local_z==0:
			try:
				self.chunks[(chunk_x, chunk_y, chunk_z - 1)].dirty=True
			except KeyError:
				pass
		if local_z==7:
			try:
				self.chunks[(chunk_x, chunk_y, chunk_z + 1)].dirty=True
			except KeyError:
				pass
		if local_y==0:
			try:
				self.chunks[(chunk_x, chunk_y - 1, chunk_z)].dirty=True
			except KeyError:
				pass
		if local_y==15:
			try:
				self.chunks[(chunk_x, chunk_y + 1, chunk_z)].dirty=True
			except KeyError:
				pass
	def setBlockState(self,x,y,z,state_id, state, update=True):
		with self.lock:
			chunk_x, chunk_y, chunk_z=Chunk.parseBlockPos(x,y,z)
			local_x=x % 8
			local_y=y % 16
			local_z=z % 8
			chunk_key=(chunk_x, chunk_y, chunk_z)
			if chunk_key not in self.chunks:
				return
			self.chunks[chunk_key].setBlockState(local_x, local_y, local_z, state_id, state, update)
			if update:
				self.updateNeighbourChunk(chunk_x, chunk_y, chunk_z, local_x, local_y, local_z)
	def update(self, x, y, z, update=True):
		with self.lock:
			chunk_x, chunk_y, chunk_z=Chunk.parseBlockPos(x,y,z)
			local_x=x % 8
			local_y=y % 16
			local_z=z % 8
			chunk_key=(chunk_x, chunk_y, chunk_z)
			if chunk_key not in self.chunks:
				return
			if update and self.chunks[chunk_key].update(local_x, local_y, local_z, update, self)==BlockUpdateResult.SUCCESS:
				self.updateNeighbourChunk(chunk_x, chunk_y, chunk_z, local_x, local_y, local_z)
	def explode(self, x, y, z, radius):
		for ran in range(radius):
			for yaw in range(18):
				for pitch in range(18):
					tx = x + (math.sin(math.radians(yaw*20)) * math.cos(math.radians(pitch*10))) * ran
					ty = y + (math.sin(math.radians(pitch*20))) * ran
					tz = z + (math.cos(math.radians(yaw*20)) * math.cos(math.radians(pitch*10))) * ran
					self.setBlock(round(tx), round(ty), round(tz), Blocks.AIR)
