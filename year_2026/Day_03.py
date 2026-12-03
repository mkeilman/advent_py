import Day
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
        #debug_print(f"SZ {size}")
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

    # rects are equal if they contain the same coords, regardless of order.
    # easiest to compare sets
    def __eq__(self, other_square):
        return set(self.coord_array) == set(other_square.coord_array)


class AdventDay(Day.Base):

    GROUND = "."

    TEST = [
        "#.#.#",
        ".....",
        "#.#.#",
        ".....",
        "#.#.#",
    ]
    

    TREE = "#"


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 3)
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
        for c in self.trees:
            for i in range(1, self.grid.size[0] - max(c)):
                s = Square.square_at_of_size(c, i)
                #debug_print(f"CHECK SQ {s.coord_array} AT {c}")
                #if s.coord_array[0] in self.trees and s.coord_array[1] in self.trees and s.coord_array[2] in self.trees and s.coord_array[3] in self.trees:
                if all([x in self.trees for x in s.coord_array]):
                    #debug_print(f"FOUND SQ SIZE {i + 1}  AT {c}")
                    n += 1
        return n




    def _parse(self):
        self.grid = Day.Grid.grid_of_size(len(self.input), len(self.input[0]))
        #debug_print(f"GRID {self.grid.size}")
        self.trees = [x for x in self.grid.flat_array if self.input[x[0]][x[1]] == AdventDay.TREE]
        #debug_print(f"TREES {self.trees}")

