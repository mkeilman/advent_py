import Day
from utils.debug import debug_print, debug_if

class Room:

    def __init__(self, name, recursive_map, mundane_map):
        self.name = name
        self.recursive_map = recursive_map
        self.mundane_map = mundane_map

        self.recursive_grid = Day.Grid.grid_of_size(len(recursive_map), len(recursive_map[0]))
        self.mundane_grid = Day.Grid.grid_of_size(len(mundane_map), len(mundane_map[0]))


class Warehouse:

    def __init__(self):
        self.rooms = dict()


    def add_room(self, room):
        self.rooms[room.name] = room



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
 
