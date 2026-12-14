class Base:

    neighborhoods = {
        "col": ((0, -1), (0, 1)),
        "row": ((-1, 0), (1, 0)),
        "corners": ((-1, -1), (-1, 1), (1, -1), (1, 1))
    }

    @staticmethod
    def grid_of_size(num_rows, num_cols):
        return Grid(Grid.coords_of_size(num_rows, num_cols))


    @staticmethod
    def coords_of_size(num_rows, num_cols):
        g = []
        for i in range(num_rows):
            r = []
            for j in range(num_cols):
                r.append((i, j))
            g.append(r)
        return g


    @staticmethod
    def add(coord1, coord2):
        return (coord1[0] + coord2[0], coord1[1] + coord2[1])


    def __init__(self, coord_array):
        self.coord_array = coord_array
        self.flat_array = [x for y in coord_array for x in y]
        self.size = (len(self.coord_array), len(self.coord_array[0]))
        self.coord_neighborhoods = {x:self.neighborhood(x) for x in self.flat_array}
        self.cols = self._cols()


    def _cols(self):
        cols = []
        for i in range(self.size[1]):
            c = []
            for j in range(self.size[0]):
                c.append((j, i))
            cols.append(c)
        return cols


    def circle(self, center, radius):
        from utils.debug import debug_print
        assert center in self.flat_array and radius >= 0
        if radius == 0:
            return [center]

        c = []
        for i in [x for x in range(-radius, radius + 1) if center[0] + x >= 0 and center[0] + x < self.size[0]]:
            for j in [x for x in range(-radius, radius + 1) if center[1] + x >= 0 and center[1] + x < self.size[1]]:
                if abs(i) + abs(j) == radius:
                    c.append((center[0] + i, center[1] + j))
        return c


    def contains(self, pos):
        return 0 <= pos[0] < self.size[0] and 0 <= pos[1] < self.size[1]
    

    def ell(self, start_pos, end_pos, direction=1):
        from utils import mathutils
        from utils.debug import debug_print
        assert direction

        ell = []
        if start_pos == end_pos:
            return [start_pos]
        corners = (
            (min(start_pos[0], end_pos[0]), min(start_pos[1], end_pos[1])),
            (min(start_pos[0], end_pos[0]), max(start_pos[1], end_pos[1])),
            (max(start_pos[0], end_pos[0]), max(start_pos[1], end_pos[1])),
            (max(start_pos[0], end_pos[0]), min(start_pos[1], end_pos[1])),
        )
        d = mathutils.sign(direction)
        c = (
            start_pos,
            corners[(corners.index(start_pos) + d + len(corners)) % len(corners)],
            end_pos,
        )
        for i in range(len(c) - 1):
            p1 = c[i]
            p2 = c[i + 1]
            for j in range(p1[1], p2[1], mathutils.sign(p2[1] - p1[1]) or 1):
                ell.append((p1[0] , j))
            for j in range(p1[0], p2[0], mathutils.sign(p2[0] - p1[0]) or 1):
                ell.append((j, p1[1]))
        ell.append(end_pos)
        return ell


    def line(self, start_pos, end_pos, allow_diags=True):
        import math
        from utils import mathutils

        def _add(coord, arr):
            if coord not in arr:
                arr.append(coord)

        assert start_pos in self.flat_array and end_pos in self.flat_array
        delta_row = end_pos[0] - start_pos[0]
        delta_col = end_pos[1] - start_pos[1]
        if delta_col == 0:
            return [(start_pos[0] + mathutils.sign(delta_row) * i, start_pos[1]) for i in range(abs(delta_row) + 1)]
        if delta_row == 0:
            return [(start_pos[0], start_pos[1] + mathutils.sign(delta_col) * i) for i in range(abs(delta_col) + 1)]
        
        col_delta_dir = mathutils.sign(delta_col)
        l = []
        rr = range(start_pos[1], end_pos[1] + col_delta_dir, col_delta_dir)
        for c in rr:
            r = start_pos[0] + math.floor((delta_row / delta_col) * (c - start_pos[1]))
            cc = c - col_delta_dir
            if not allow_diags and cc in rr and (r, cc) in self.flat_array:
                _add((r, cc), l)
            _add((r, c), l)
        return l


    def neighborhood(self, pos, include=("row", "col")):
        from utils import mathutils
        from utils.debug import debug_print

        if any([x not in Grid.neighborhoods.keys() for x in include]):
            raise ValueError(f"invalid inclusion: {include}")

        n = []
        s = mathutils.sum([Grid.neighborhoods[x] for x in include], init_val=())
        for p in s:
            q = (pos[0] + p[0], pos[1] + p[1])
            if self.contains(q):
                n.append(q)
        return n


class Grid(Base):
    pass


class MazeGrid(Grid):

    def __init__(self, maze_strings, floor_token=None, wall_token=None):
         self.map_strings = maze_strings
         self.floor_token = floor_token or "."
         self.wall_token = wall_token or "#"
         super().__init__(Grid.coords_of_size(len(maze_strings), len(maze_strings[0])))


    def is_floor(self, coord):
            return self.token_at(coord) == self.floor_token
    
        
    def is_wall(self, coord):
        return self.token_at(coord) == self.wall_token


    def reachable_neighbors(self, coord, already_reached=None):
        r = already_reached or []
        return [
            x for x in self.neighborhood(coord) if self.is_floor(x) and x not in r
        ]

    
    def token_at(self, coord):
        """Returns the character in the input at the given coordinate
        
        Args:
            coord (tuple): coordinate of interest

        Returns (sring): the character at that coordinate
        """
        return self.maze_strings[coord[0]][coord[1]]


    

