# Voronout

This Python module, given a set of points in a two-dimensional space with `grid_width` and `grid_height`,
creates a simplified [Voronoi diagram](https://en.wikipedia.org/wiki/Voronoi_diagram).

As an example, 

```Python
VoronoiGrid(
	grid_orientation = VoronoiGridOrientation.TOP_LEFT,
	grid_points = [(494, 87), (261, 365), (444, 338), (29, 503), (199, 281), (341, 15), (370, 418), (97, 171)],
	grid_width = 512,
	grid_height = 512
)
``` 

produces this:

![VoronoiGrid example](screenshots/voronoi_grid_demo.png)

Each diagram region is marked by a different color. 

The white tiles mark " edges " - tiles that can be considered bridges between two regions.

The diagram's " simplification " is scaling `grid_width` and `grid_height` down to `VORONOI_GRID_*_IN_CELLS` dimensions. 

Instead of calculating every single point in the original space's distance to each `grid_point` to determine the diagram's regions, 
we figure out which cell each of those points falls into. We then figure for each cell which of the " region point ones " it's 
closest to.

Each diagram is marked by a different color. The cells colored white are " edge " cells - ones that can be considered " between "
two regions without " infringing " on either of their actual dimensions. 

The black dots mark the original `grid_points`. Translating any point in the original space can be done by scaling its `x` and `y`
by `VoronoiGrid.interval*`:

```Python
scaled_x = floor(x/width_interval)
scaled_y = floor(y/height_interval)
```

`grid_orientation` sets which of the grid's four corners are `(0, 0)`.