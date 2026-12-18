from dataclasses import dataclass, field
from uuid import uuid4

@dataclass
class VoronoiCell:
	x: int
	y: int
	
	point_x: float
	point_y: float
	
	region_id: uuid4 = field(default = None)
	cell_id: uuid4 = field(default_factory = uuid4)
	
	def cell_dist(self, other_cell: VoronoiCell):
		return abs(self.x - other_cell.x) + abs(self.y - other_cell.y)