import Day
from Grid import Grid, MazeGrid
from utils.debug import debug_print, debug_if

class Room:

    FLOOR = "."
    WALL = "#"

    TOP = "_top"
    RIGHT = "_right"
    BOTTOM = "_bottom"
    LEFT = "_left"

    def __init__(self, name, recursive_map, mundane_map):
        import itertools

        self.name = name
        self.recursive_map = recursive_map
        self.mundane_map = mundane_map

        #self.recursive_grid = Grid.grid_of_size(len(recursive_map), len(recursive_map[0]))
        #self.mundane_grid = Grid.grid_of_size(len(mundane_map), len(mundane_map[0]))

        self.recursive_grid = MazeGrid(recursive_map)
        self.mundane_grid = MazeGrid(mundane_map)

        # doors always in the middle of a perimeter  wall
        self.doors = {
            Room.TOP: (0, (self.mundane_grid.size[1] - 1) // 2),
            Room.RIGHT: ((self.mundane_grid.size[0] - 1) // 2, self.mundane_grid.size[1] - 1),
            Room.BOTTOM: (self.mundane_grid.size[0] - 1, (self.mundane_grid.size[1] - 1) // 2 ),
            Room.LEFT: ((self.mundane_grid.size[0] - 1) // 2, 0),
        }

        self.door_paths = dict()
        for pair in itertools.combinations(self.doors.keys(), 2):
            self.door_paths[pair] = self._door_path(pair)

        p = self._path(self.doors[Room.TOP], self.doors[Room.RIGHT])
        debug_print(f"T-R {p}")


    def _door_path(self, door_pair):
        start = door_pair[0]
        end = door_pair[1]
        if start == end:
            return []

        pos = start
        path = [pos]


    def _floor_neighbors(self, pos):
        return [x for x in self.mundane_grid.neighborhood(pos) if self.mundane_map[x[0]][x[1]] == Room.FLOOR]


    def _path(self, start, end, p=None, depth=0):
        if start == end:
            return []

        if p is None:
            p = []

        p.append(start)
        n = [x for x in self._floor_neighbors(start) if x not in p]
        if end in n:
            p.append(n)
            p.append(end)
            return p
    
        for next in n:
            p.extend(self._path(next, end, p, depth=depth+1))
            if end in p:
                return p

        return p


class Warehouse:

    MAIN_ROOM_NAME = "T"

    MODE_MUNDANE = "mundane"
    MODE_RECURSIVE = "recursive"

    def __init__(self):
        self.rooms = dict()


    def add_room(self, room):
        self.rooms[room.name] = room


    def deploy(self, mode=MODE_RECURSIVE, recursion_depth=1):
        pass


    def main_room(self):
        return self.rooms.get(Warehouse.MAIN_ROOM_NAME)



class AdventDay(Day.Base):

    TEST = [
        "Room \"T\":",
        "",
        "92tt9",
        "2929t",
        "TTt2T",
        "ttt29",
        "99t9t",
        "",
        "##.##",
        "##..#",
        "..#..",
        "#...#",
        "##.##",
        "",
        "",
        "Room \"t\":",
        "",
        "t9tt9",
        "9t2tt",
        "t9t9t",
        "tt22t",
        "9tt29",
        "",
        "##.##",
        "##..#",
        "..#..",
        "#..##",
        "##.##",
        "",
        "",
        "Room \"9\":",
        "",
        "92229",
        "ttt9t",
        "t2ttt",
        "t9t29",
        "9tt9t",
        "",
        "##.##",
        "###.#",
        "..#..",
        "#.###",
        "##.##",
        "",
        "",
        "Room \"2\":",
        "",
        "92299",
        "222t2",
        "222t2",
        "9t222",
        "29229",
        "",
        "##.##",
        "#..##",
        "..#..",
        "##..#",
        "##.##",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 12)
        self.add_args(run_args)


    def run(self):
        n = 0
        self._parse()
        debug_print(f"BUILT {len(self.warehouse.rooms)} ROOMS")
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


    def _parse(self):
        import re

        self.warehouse = Warehouse()
        in_room = False
        blank_count = 0
        recursive_map = None
        mundane_map = None
        curr_map = None
        room_name = None
        for line in self.input:
            if not line:
                blank_count += 1
                if in_room:
                    # now between rooms
                    if blank_count > 1:
                        #debug_print(f"ROOM {room_name} MAPS {recursive_map} {mundane_map}")
                        self.warehouse.add_room(Room(room_name, recursive_map, mundane_map))
                        in_room = False
                        recursive_map = None
                        mundane_map = None
                        room_name = None
                        continue
                    # have not filled in the current map yet
                    if not curr_map:
                        continue

                    # next map
                    curr_map = mundane_map
                    
                continue

            if "Room" in line:
                in_room = True
                blank_count = 0
                recursive_map = []
                mundane_map = []
                curr_map = recursive_map
                room_name = re.findall(r"\"(\w+)\"", line)[0]
                debug_print(f"FOUND ROOM {room_name}")
                continue

            if in_room:
                blank_count = 0
                curr_map.append(line)

        # last room
        if in_room:
            self.warehouse.add_room(Room(room_name, recursive_map, mundane_map))
 
