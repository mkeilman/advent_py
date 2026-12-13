import Day
from Grid import Grid
from utils.debug import debug_print, debug_if
from utils import collectionutils
from utils import mathutils
import re

class Shape:

    EMPTY = "."
    FULL = "#"

    def __init__(self, shape_grid, shape_prototype, shape_id=None):
        self.shape_prototype = shape_prototype
        self.shape_id = shape_id or collectionutils.random_base62(8)
        self.shape_grid = shape_grid
        self.flat_grid = collectionutils.flatten(self.shape_grid)
        self.num_full = mathutils.sum([int(x == Shape.FULL) for x in self.flat_grid])
        self.size = (len(shape_grid), len(shape_grid[0]))
        self.area = mathutils.product(self.size)


    def __repr__(self):
        return "\n".join(self.shape_grid)
        #return f"{self.shape_grid}"


    def clone(self):
        return Shape(self.shape_grid, self.shape_prototype)


    # flip around the specified axis
    def flip(self, axis):
        if axis == 0:
            return Shape(self.shape_grid[::-1], self.shape_prototype)
        return Shape([x[::-1] for x in self.shape_grid], self.shape_prototype)
        

    # 90 degrees at a time around the center, preserving the id
    def rotate(self, direction):
        d = mathutils.sign(direction)
        if not d:
            return Shape(self.shape_grid, self.shape_prototype)
        g = []
        for i in range(self.size[0]):
            r = ""
            for j in range(self.size[1]):
                r += self.shape_grid[j][i]
            g.append(r)
        return Shape(g, self.shape_prototype).flip(1 if d == 1 else 0)


class Region:

    @classmethod
    def bounds(cls, shape, coords):
        return {
            "row": {
                "min": coords[0],
                "max": coords[0] + shape.size[0] - 1
            },
            "col": {
                "min": coords[1],
                "max": coords[1] + shape.size[1] - 1
            },
        }

    @classmethod
    def overlap(cls, shape_entry0, shape_entry1):
        def _does_overlap(b0, b1):
            for d in ("row", "col"):
                if b1[d]["min"] > b0[d]["max"] or b1[d]["max"] < b0[d]["min"]:
                    return False
            return True

        b0 = shape_entry0["bounds"]
        b1 = shape_entry1["bounds"]
        if not _does_overlap(b0, b1):
            return []
        
        # check x
        o = []
        for r in max(b0["row"]["min"],  b1["row"]["min"]), min(b0["row"]["max"], b1["row"]["max"]):
            for c in max(b0["col"]["min"], b1["col"]["min"]), min(b0["col"]["max"], b1["col"]["max"]):
                o.append((r, c))

        return o


    def __init__(self, size, shape_prototypes, required_shapes):
        self.size = size
        self.grid = Grid.grid_of_size(*self.size)
        self.area = size[0] * size[1]
        self.shape_prototypes = shape_prototypes
        self.required_shapes = required_shapes
        self.num_required = mathutils.sum(self.required_shapes)

         # a region is valid if its area is at least as big as all the filled shape sections
        required_full = mathutils.sum([self.required_shapes[i] * x.num_full for i, x in enumerate(self.shape_prototypes)])
        self.valid = required_full <= self.area

        # a region is trivial if all the required shapes can be placed without overlap
        # that is they tile the region
        min_rows = mathutils.sum([self.required_shapes[i] * x.size[0] for i, x in enumerate(self.shape_prototypes)])
        min_cols = mathutils.sum([self.required_shapes[i] * x.size[1] for i, x in enumerate(self.shape_prototypes)])
        #debug_print(f"MR {min_rows} MC {min_cols} SZ {self.size}")
        self.trivial = min_rows <= self.size[0] and min_cols <= self.size[1]
        #debug_print(f"A {self.area} NA {mathutils.sum([self.required_shapes[i] * x.area for i, x in enumerate(self.shape_prototypes)])} V? {self.required_full} {self.valid} T? {self.trivial}")
        self.shapes_dict = {}
        self.filled = self.size[0] * []
        for i in range(self.size[0]):
            self.filled.append(self.size[1] * [False])


    def __repr__(self):
        txt = []
        for r in range(self.size[0]):
            row = ""
            for c in range(self.size[1]):
                row += Shape.FULL if self.filled[r][c] else Shape.EMPTY
            txt.append(row)
        return "\n".join(txt)


    # add a shape with the upper left corner at the given coords
    def add_shape(self, shape, coords=(0, 0)):
        def _fill(b, g):
            for r in range(b["row"]["min"], b["row"]["max"] + 1):
                i = r - b["row"]["min"]
                for c in range(b["col"]["min"], b["col"]["max"] + 1):
                    j = c - b["col"]["min"]
                    self.filled[r][c] = self.filled[r][c] or g[i][j] == Shape.FULL


        if shape.shape_id in self.shapes_dict:
            shape = shape.clone()
        b = Region.bounds(shape, coords)
        shape_entry = {
            "shape": shape,
            "bounds": b
        }
        if self.fits(shape_entry, coords):
            self.shapes_dict[shape.shape_id] = shape_entry
            _fill(b, shape.shape_grid)
            return True
        debug_print(f"CANNOT FIT\n{shape} AT {coords}")
        return False


    # since all shapes are continuous they must be offest from each other by
    # at least 1 row and column
    # WLOG put the first required shape at 0, 0 (???)
    def add_all_required(self):
        #debug_print(f"REQ: {self.required_shapes}")
        req = [(i, x) for (i, x) in enumerate(self.required_shapes) if x]
        debug_print(f"REQ: {req}")
        i0 = req[0][0]
        n0 = req[0][1]
        c0 = (0, 0)
        self.add_shape(self.get_shape(i0), coords=c0)
        last_coord = c0
        req[0] = (i0, n0 - 1)
        for i, p in req:
            c = 0
            s = self.get_shape(i)
            #debug_print(f"TRY {p}\n{s}")
            # 
            for _ in range(p):
                pass
        pass


    def fits(self, shape_entry, coords):
        shape = shape_entry["shape"]
        # check that the shape is inside the region
        if not (0 <= (coords[0] + shape.size[0]) <= self.size[0] and 0 <= (coords[1] + shape.size[1]) <= self.size[1]):
            return False
        
        for s_id in self.shapes_dict:
            s = self.shapes_dict[s_id]
            # if the bounds do not overlap, the new shape fits
            overlap = Region.overlap(s, shape_entry)
            if not overlap:
                continue

            # at most one shape can be FULL at this coordinate if they are to fit together
            grid = shape.shape_grid
            bounds = shape_entry["bounds"]
            g = s["shape"].shape_grid
            b = s["bounds"]
            for oc in overlap: 
                if grid[oc[0] - bounds["row"]["min"]][oc[1] - bounds["col"]["min"]] == Shape.FULL and \
                g[oc[0] - b["row"]["min"]][oc[1] - b["col"]["min"]] == Shape.FULL:
                    return False

        return True
    

    def get_shape(self, index):
        return self.shape_prototypes[index].clone()


    def is_coord_in_shape(self, coord, shape_id):
        b = self.shapes_dict[shape_id]["bounds"]
        return b[0][0] < coord[0] < b[0][1] and b[1][0] < coord[1] < b[1][1]
    

    def _shape_coord_ranges(self, shape):
        return range(self.size[0] - shape.size[0]), range(self.size[1] - shape.size[1])


class AdventDay(Day.Base):

    TEST = [
        "0:",
        "###",
        "##.",
        "##.",
        "",
        "1:",
        "###",
        "##.",
        ".##",
        "",
        "2:",
        ".##",
        "###",
        "##.",
        "",
        "3:",
        "##.",
        "###",
        "##.",
        "",
        "4:",
        "###",
        "#..",
        "###",
        "",
        "5:",
        "###",
        ".#.",
        "###",
        "",
        "4x4: 0 0 0 0 2 0",
        "12x5: 1 0 1 0 2 2",
        "12x5: 1 0 1 0 3 2",
    ]

    SIMPLE = [
        "0:",
        "##",
        "##",
        "",
        "4x4: 4",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2025, 12)
        self.add_args(run_args)
        self.regions = []


    def run(self):
        #self.input = AdventDay.SIMPLE
        n = 0
        self._parse()
        v = [x for x in self.regions if x.valid]
        t = [x for x in v if x.trivial]
        debug_print(f"N {len(self.regions)} V {len(v)} T {len(t)}")
        for i, r in enumerate(v):
            #debug_print(f"FIT ALL IN {i} T? {r.trivial}")
            r.add_all_required()
        return n
 

    def _parse(self):
        in_shape = False
        s = None
        s_p = None
        shapes = []
        for line in self.input:
            if not line:
                if in_shape:
                    shapes.append(Shape(s, s_p))
                in_shape = False
                continue
            m = re.match(r"^(\d):", line)
            if m:
                in_shape = True
                s_p = int(m.group(1))
                s = []
                continue
            if in_shape:
                s.append(line)
            m = re.match( r"^(\d+)x(\d+)", line)
            if m:
                self.regions.append(
                    Region(
                        (int(m.group(1)), int(m.group(2))),
                        shapes,
                        [int(x) for x in re.findall(r"\d+", line.split(":")[1])]
                    )
                )
            
