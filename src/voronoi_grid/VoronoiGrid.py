from .voronoi_grid_data.VoronoiCell import VoronoiCell

from .voronoi_grid_data.VoronoiRegion import VoronoiRegion

from .VoronoiGridOrientation import VoronoiGridOrientation

from math import floor

from random import sample

from collections import Counter

from uuid import uuid4

VORONOI_GRID_WIDTH_IN_CELLS = 10
VORONOI_GRID_HEIGHT_IN_CELLS = 10

# For examining cells to the N/S/E/W of a given cell
CELL_DELTAS = ((0, -1), (1, 0), (0, 1), (-1, 0),)

class VoronoiGrid:
	def __init__(self, grid_orientation: VoronoiGridOrientation, grid_points: tuple[[float, float]], grid_width: int, grid_height: int):
		if grid_width > 0 and grid_height > 0:
			if grid_points:
				self.grid_orientation = grid_orientation
				
				self.grid_width = grid_width
				self.grid_height = grid_height
				
				self.interval_width = floor(self.grid_width / VORONOI_GRID_WIDTH_IN_CELLS)
				self.interval_height = floor(self.grid_height / VORONOI_GRID_HEIGHT_IN_CELLS)
				
				self.grid_cells = [[VoronoiCell(x = x, y = y, point_x = x * self.interval_width, point_y = y * self.interval_height) for y in range(VORONOI_GRID_HEIGHT_IN_CELLS)] for x in range(VORONOI_GRID_WIDTH_IN_CELLS)]
				self.grid_cells_by_id = {grid_cell.cell_id: grid_cell for grid_cell_row in self.grid_cells for grid_cell in grid_cell_row}
				
				self.voronoi_regions = {}
				
				try:
					for grid_point in grid_points:
						[grid_point_x, grid_point_y] = grid_point
						grid_point_cell_id = self._translate_point_to_cell(point_x = grid_point_x, point_y = grid_point_y)
						
						voronoi_region = VoronoiRegion(point_x = grid_point_x, point_y = grid_point_y, point_cell_id = grid_point_cell_id)
						self.voronoi_regions[voronoi_region.region_id] = voronoi_region
				except:
					raise RuntimeError(f"Issue with provided grid_points {grid_points}")
					
				voronoi_points_cell_map = {voronoi_region.point_cell_id: voronoi_region_id for (voronoi_region_id, voronoi_region) in self.voronoi_regions.items()}
								
				for (grid_cell_id, grid_cell) in self.grid_cells_by_id.items():
					region_cells_sorted_by_distance = sorted(voronoi_points_cell_map.keys(), key = lambda o: grid_cell.cell_dist(other_cell = self.grid_cells_by_id[o]))
					cell_region_id = voronoi_points_cell_map[region_cells_sorted_by_distance[0]]
										
					self.grid_cells_by_id[grid_cell_id].region_id = cell_region_id
					
				self.region_edge_points = []
				
				grid_cells_list = list(self.grid_cells_by_id.keys())
				# Done in random order for additional variety
				cells_to_check = sample(grid_cells_list, k = len(grid_cells_list))
									
				for cell_to_check in cells_to_check:
					grid_cell = self.grid_cells_by_id[cell_to_check]
					
					cell_region_id = grid_cell.region_id
					if self._is_edge_cell(cell = grid_cell, region_id = cell_region_id):
						self.region_edge_points.append(grid_cell.cell_id)
			else:
				raise RuntimeError(f"Invalid grid_points {grid_points}")
		else:
			raise RuntimeError(f"Invalid grid width, height {grid_width}, {grid_height}")
			
	def _translate_point_to_cell(self, point_x: float, point_y: float) -> uuid4:
		base_x_from_0 = self.grid_orientation == VoronoiGridOrientation.TOP_LEFT or self.grid_orientation == VoronoiGridOrientation.BOTTOM_LEFT
		
		base_cell_x = (point_x/self.grid_width) * 10
		cell_x = floor(base_cell_x) if base_x_from_0 else floor(VORONOI_GRID_WIDTH_IN_CELLS - base_cell_x)
		
		base_y_from_0 = self.grid_orientation == VoronoiGridOrientation.TOP_LEFT or self.grid_orientation == VoronoiGridOrientation.TOP_RIGHT
		
		base_cell_y = (point_y/self.grid_height) * 10
		cell_y = floor(base_cell_y) if base_y_from_0 else floor(VORONOI_GRID_HEIGHT_IN_CELLS - base_cell_y)
		
		return self.grid_cells[cell_x][cell_y].cell_id
		
	def _is_edge_cell(self, cell: VoronoiCell, region_id: uuid4) -> bool:
		# Don't consider any prospective edge cells surrounded on all sides by cells in the same region or already neighboring an edge cell
		delta_cells_are_in_region = []
		delta_cells_are_edge_cells = []
		
		cx_counter = Counter()
		cy_counter = Counter()
		
		for [dx, dy] in CELL_DELTAS:
			cdx = cell.x + dx
			cdy = cell.y + dy
			
			if 0 <= cdx < VORONOI_GRID_WIDTH_IN_CELLS and 0 <= cdy < VORONOI_GRID_HEIGHT_IN_CELLS:
				delta_cell = self.grid_cells[cdx][cdy]
								
				delta_cells_are_in_region.append(delta_cell.region_id == region_id)
				delta_cells_are_edge_cells.append(delta_cell.cell_id in self.region_edge_points)
				
				if cdx == cell.x:
					cx_counter[delta_cell.region_id.hex]+=1
					
				if cdy == cell.y:
					cy_counter[delta_cell.region_id.hex]+=1
		
		[_, cx_most_common_count] = cx_counter.most_common(n = 1)[0]
		[_, cy_most_common_count] = cy_counter.most_common(n = 1)[0]
		
		# Don't consider any prospective edge cells neighbored on both sides, on any axis, by cells of the same region OR on the edges of the grid
		cx_check = cx_most_common_count > 1 or cx_counter.total() < 2
		cy_check = cy_most_common_count > 1 or cy_counter.total() < 2
		
		return not all(delta_cells_are_in_region) and not any(delta_cells_are_edge_cells) and not cx_check and not cy_check
