import py5

from voronoi_grid import VoronoiGrid, VoronoiGridOrientation
from voronoi_grid.VoronoiGrid import VORONOI_GRID_WIDTH_IN_CELLS, VORONOI_GRID_HEIGHT_IN_CELLS

from math import floor, ceil
from random import randint, randrange

demo_width = 512
demo_height = 512

edge_color = "#ffffff"

def _random_color():
	r = randint(0, 255)
	g = randint(0, 255)
	
	b = randint(0, 255)
	return f"#{r:02x}{g:02x}{b:02x}"

def setup():
	py5.size(demo_width, demo_height)
	
	num_test_points = 8
	
	width_intervals = [(0, demo_width)]
	height_intervals = [(0, demo_height)]
		
	width_cell_interval = demo_width/VORONOI_GRID_WIDTH_IN_CELLS
	height_cell_interval = demo_height/VORONOI_GRID_HEIGHT_IN_CELLS
		
	test_points = []
	for _ in range(num_test_points):
		width_interval_ind = randrange(0, len(width_intervals))
		width_interval = width_intervals.pop(width_interval_ind)
		
		height_interval_ind = randrange(0, len(height_intervals))
		height_interval = height_intervals.pop(height_interval_ind)
		
		[width_interval_min, width_interval_max] = width_interval
		[height_interval_min, height_interval_max] = height_interval
		
		test_point_x = randrange(width_interval_min, width_interval_max)
		test_point_y = randrange(height_interval_min, height_interval_max)
				
		test_points.append((test_point_x, test_point_y))
		
		x_cell_bound_min = floor(test_point_x/width_cell_interval)
		x_cell_bound_max = x_cell_bound_min + 1
		
		width_interval_min_max = ceil(width_cell_interval * x_cell_bound_min)
		width_interval_max_min = ceil(width_cell_interval * x_cell_bound_max)
				
		if width_interval_min != width_interval_min_max:
			width_intervals.append((width_interval_min, width_interval_min_max))
		
		if width_interval_max_min != width_interval_max:
			width_intervals.append((width_interval_max_min, width_interval_max))
		
		y_cell_bound_min = floor(test_point_y/height_cell_interval)
		y_cell_bound_max = y_cell_bound_min + 1
		
		height_interval_min_max = ceil(height_cell_interval * y_cell_bound_min)
		height_interval_max_min = ceil(height_cell_interval * y_cell_bound_max)
		
		if height_interval_min != height_interval_min_max:
			height_intervals.append((height_interval_min, height_interval_min_max))
		
		if height_interval_max_min != height_interval_max:
			height_intervals.append((height_interval_max_min, height_interval_max))
				
	print(test_points)
	demo_grid = VoronoiGrid(grid_orientation = VoronoiGridOrientation.TOP_LEFT, grid_points = test_points, grid_width = demo_width, grid_height = demo_height)
	
	voronoi_regions = list(demo_grid.voronoi_regions.values())
	
	region_color_map = {voronoi_region_id: _random_color() for (voronoi_region_id, voronoi_region) in demo_grid.voronoi_regions.items()}
	
	for grid_cell_row in demo_grid.grid_cells:
		for grid_cell in grid_cell_row:
			grid_cell_region_id = grid_cell.region_id
			fill_color = edge_color if grid_cell.cell_id in demo_grid.region_edge_points else region_color_map[grid_cell_region_id]
			
			py5.fill(fill_color)
			py5.rect(grid_cell.point_x, grid_cell.point_y, demo_grid.interval_width, demo_grid.interval_height)
	
	py5.fill("#000000")		
	for [test_point_x, test_point_y] in test_points:
		py5.circle(test_point_x, test_point_y, 4)
		
	py5.save_frame(f"screenshots/voronoi_grid_demo.png")

py5.run_sketch()
