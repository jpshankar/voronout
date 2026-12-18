from voronoi_grid import VoronoiGrid, VoronoiGridOrientation

import pytest

test_single_point = tuple(((25, 25),))

def test_handling_invalid_width():
	with pytest.raises(RuntimeError):
		VoronoiGrid(grid_orientation = VoronoiGridOrientation.TOP_LEFT, grid_points = test_single_point, grid_width = 0, grid_height = 100)
	
def test_handling_invalid_height():
	with pytest.raises(RuntimeError):
		VoronoiGrid(grid_orientation = VoronoiGridOrientation.TOP_LEFT, grid_points = test_single_point, grid_width = 100, grid_height = 0)
	
def test_handling_empty_grid_points():
	with pytest.raises(RuntimeError):
		VoronoiGrid(grid_orientation = VoronoiGridOrientation.TOP_LEFT, grid_points = tuple(), grid_width = 100, grid_height = 100)
	
def test_handling_invalid_grid_points():
	with pytest.raises(RuntimeError):
		VoronoiGrid(grid_orientation = VoronoiGridOrientation.TOP_LEFT, grid_points = tuple((25,)), grid_width = 100, grid_height = 100)

@pytest.mark.parametrize("test_orientation, expected_cell_x, expected_cell_y", [[VoronoiGridOrientation.TOP_LEFT, 2, 2], [VoronoiGridOrientation.BOTTOM_LEFT, 2, 7], [VoronoiGridOrientation.TOP_RIGHT, 7, 2], [VoronoiGridOrientation.BOTTOM_RIGHT, 7, 7]])
def test_grid_orientation_mapping(test_orientation, expected_cell_x, expected_cell_y):
	test_grid = VoronoiGrid(grid_orientation = test_orientation, grid_points = test_single_point, grid_width = 100, grid_height = 100)
	test_point_region_cell_id = list(test_grid.voronoi_regions.values())[0].point_cell_id
	
	test_point_region_cell = test_grid.grid_cells_by_id[test_point_region_cell_id]
	
	assert test_point_region_cell.x == expected_cell_x
	assert test_point_region_cell.y == expected_cell_y
	
def test_cell_region_mapping():
	test_point_0 = (25, 25)
	test_point_1 = (75, 25)
	
	test_points = tuple((test_point_0, test_point_1,))
	test_grid = VoronoiGrid(grid_orientation = VoronoiGridOrientation.TOP_LEFT, grid_points = test_points, grid_width = 100, grid_height = 100)
	
	voronoi_regions = list(test_grid.voronoi_regions.values())
	
	test_point_0_region_id = voronoi_regions[0].region_id
	test_point_1_region_id = voronoi_regions[1].region_id
	
	assert test_grid.grid_cells[2][3].region_id == test_point_0_region_id
	assert test_grid.grid_cells[7][2].region_id == test_point_1_region_id
	
def test_edge_cells():
	test_point_0 = (25, 25)
	test_point_1 = (75, 75)
	
	test_points = tuple((test_point_0, test_point_1,))
	test_grid = VoronoiGrid(grid_orientation = VoronoiGridOrientation.TOP_LEFT, grid_points = test_points, grid_width = 100, grid_height = 100)
		
	should_be_edge_cell_id = test_grid.grid_cells[3][7].cell_id
	should_not_be_edge_cell_id = test_grid.grid_cells[3][6].cell_id
	
	assert test_grid.region_edge_points