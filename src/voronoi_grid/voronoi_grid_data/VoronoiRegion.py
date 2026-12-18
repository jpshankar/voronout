from dataclasses import dataclass, field
from uuid import uuid4

@dataclass
class VoronoiRegion:
	point_x: float
	point_y: float
	
	point_cell_id: uuid4
	region_id: uuid4 = field(default_factory = uuid4)