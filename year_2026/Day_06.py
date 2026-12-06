import Day
from utils.debug import debug_print, debug_if

class LightGrid:
     
    def __init__(self, grid_str):
        self.connections = dict()
        self.nodes = set()

        for line in grid_str:
            node = line[0]
            cx = line[2:].split(",")
            self.connections[node] = cx
            self.nodes.add(node)
            self.nodes.update(cx)

        # ensure we have an exhaustive list of connections
        # for every node
        for n in self.nodes:
            # not every node will have an entry; add those here
            if n not in  self.connections:
                self.connections[n] = []
            ncx = self.connections[n]
            for c in [x for x in self.connections.keys() if x != n and x not in ncx and n in self.connections[x]]:
                self.connections[n].append(c)

    # corners have 2 connections
    def corners(self):
        return [x for x in self.nodes if len(self.connections[x]) == 2]
    
    def size(self):
        return len(self.nodes)

    def side_len(self):
        import math
        return int(math.sqrt(self.size()))

    # sides have 3 connections
    def sides(self):
        return [x for x in self.nodes if len(self.connections[x]) == 3]


class AdventDay(Day.Base):

    TEST = [
        "7-8",
        "6-9,8",
        "1-4,6",
        "5-7,6,2",
        "9-2,4",
        "3-1",
        "8-3",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 6)
        self.add_args(run_args)


    def run(self):
        n = 0
        self.light_grid = LightGrid(self.input)
        debug_print(f"GRID SIZE {self.light_grid.size()} SIDE {self.light_grid.side_len()}")
        debug_print(f"SIDES {self.light_grid.sides()} CORNERS {self.light_grid.corners()}")
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


 
