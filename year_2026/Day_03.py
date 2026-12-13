import Day
from Grid import Grid
from utils.debug import debug_print, debug_if

class Square:

    # squares have:
    #   4 different coordinates
    #   2 different rows
    #   2 different columns
    #   same dist between the 2 rows and 2 cols
    @classmethod
    def is_square(cls, _coord_array):
        if len(_coord_array) != 4 or len(set(_coord_array)) != 4:
            return False
        r = set([x[0] for x in _coord_array])
        c = set([x[1] for x in _coord_array])
        if len(r) != 2 or len(c) != 2:
            return False
        lr = list(r) 
        lc = list(c)
        return abs(lr[1] - lr[0]) == abs(lc[1] - lc[0])

    @classmethod
    def square_at_of_size(cls, top_left_corner, size):
        return Square(
            [
                top_left_corner,
                (top_left_corner[0], top_left_corner[1] + size),
                (top_left_corner[0] + size, top_left_corner[1]),
                (top_left_corner[0] + size, top_left_corner[1] + size)
            ]
        )


    def __init__(self, _coord_array):
        if not Square.is_square(_coord_array):
            raise ValueError(f"invalid coordinates: {_coord_array}")
        self.coord_array = _coord_array
        self.rows = [x[0] for x in self.coord_array]
        self.cols = [x[1] for x in self.coord_array]
        self.size = abs(self.rows[1] - self.rows[0]) + abs(self.cols[1] - self.cols[0])

    # rects are equal if they contain the same coords, regardless of order.
    # easiest to compare sets
    def __eq__(self, other_square):
        return set(self.coord_array) == set(other_square.coord_array)

    # "rotates" clockwise around top left corner
    def rotated_coords(self, rotation=0):
        if not rotation:
            return self.coord_array
        r = [
            self.coord_array[0],
            (self.coord_array[1][0] + rotation, self.coord_array[1][1] - rotation),
            (self.coord_array[3][0], self.coord_array[3][1] - 2 * rotation),
            (self.coord_array[2][0] - rotation, self.coord_array[2][1] - rotation)
        ]
        #debug_print(f"SZ {self.size} R {rotation}: {self.coord_array} -> {r}")
        return r



class AdventDay(Day.Base):

    GROUND = "."

    TEST = [
        "..#....",
        "....#..",
        ".#....#",
        "...#...",
        "#....#.",
        "..#....",
        "....#..",
    ]
    

    TREE = "#"


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 3)
        self.args_parser.add_argument(
            "--include-rotations",
            action=argparse.BooleanOptionalAction,
            default=False,
            dest="include_rotations",
        )
        self.add_args(run_args)


    def run(self):
        n = 0
        self._parse()
        n = self._find_squares()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n

 
    def _find_squares(self):
        n = 0
        # squares must fit smallest dimension
        # assumes grid itself is square
        #debug_print(f"CHECKING {len(self.trees)} TREES")
        for c in self.trees:
            m = 0
            d = 0 if self.include_rotations else max(c)
            # this can be whittled down further based on the location of the
            # coordinate relative to the boundary
            max_square_size = self.grid.size[0] - d
            #debug_print(f"MAX SQ {max_square_size}")
            for i in range(1, max_square_size):
                s = Square.square_at_of_size(c, i)
                #debug_print(f"CHECK SQ {s.coord_array} AT {c}")
                if all([x in self.trees for x in s.coord_array]):
                    n += 1
                    m += 1
                if not self.include_rotations:
                    continue
                #if m:
                #    debug_print(f"FOUND {m} UNROTATED SQ SIZE {i + 1} AT {c}")
                for r in range(1, i):
                    rs = s.rotated_coords(r)
                    #debug_print(f"CHECK SQ SIZE {i + 1} ROTATED {r} AT {c}: {rs}")
                    if all([x in self.trees for x in rs]):
                        #debug_print(f"FOUND SQ SIZE {i + 1} ROTATED {r} AT {c}: {rs}")
                        n += 1
                        m += 1
            #debug_print(f"FOUND {m} SQ AT {c}; TOTAL {n}")
        return n


    def _parse(self):
        self.grid = Grid.grid_of_size(len(self.input), len(self.input[0]))
        #debug_print(f"GRID {self.grid.size}")
        self.trees = [x for x in self.grid.flat_array if self.input[x[0]][x[1]] == AdventDay.TREE]
