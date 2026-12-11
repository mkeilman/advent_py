import Day
from utils.debug import debug_print, debug_if

class Robot:

    MOVES = {
        "D": (1, 0),
        "U": (-1, 0),
        "R": (0, 1),
        "L": (0, -1),
    }
     
    def __init__(self, initial_pos):
        self.pos = initial_pos

    def move_robot(self, move):
        self.pos = Day.Grid.add(self.pos, Robot.MOVES[move])


class Region:

    CRYSTAL = "#"
    OPEN = "."
    ROBOT = "@"
    SHELTER = "S"

    def __init__(self, input):
        self.input = input
        self.grid = Day.Grid.grid_of_size(len(self.input), len(self.input[0]))

        # shelters and crystals are fixed
        self.shelters = [x for x in self.grid.flat_array if self._input_at(x) == Region.SHELTER]
        self.crystals = [x for x in self.grid.flat_array if self._input_at(x) == Region.CRYSTAL]

        self.robots = [Robot(x) for x in self.robot_spaces()]
        debug_print(f"REGION HAS {len(self.robots)} ROBOTS")


    def _input_at(self, coord):
        return self.input[coord[0]][coord[1]]


    def can_move(self, robot):
        n = self.grid.neighborhood(robot.pos)
        return n in self.shelters or n in self.open_spaces()


    def open_spaces(self):
        return [x for x in self.grid.flat_array if self._input_at(x) == Region.OPEN]


    def open_neighbors(self, coord):
        return [x for x in self.grid.neighborhood(coord) if self._input_at(x) == Region.OPEN]
        
    
    def robot_spaces(self):
        return [x for x in self.grid.flat_array if self._input_at(x) == Region.ROBOT]


    def robot_path_to_shelter(self, robot, shelter_coord):
        path = []
        start = robot.pos
        


    def move_robot(self, robot, move):
        c = robot.pos
        robot.move(move)
        self.set_input_value_at(c, Region.OPEN)
        self.set_input_value_at(robot.pos, Region.ROBOT)


class AdventDay(Day.Base):

    TEST = [
        "###################",
        "#@#...#@....#@....#",
        "#.#.#.#.###.#.#####",
        "#...#.#.#.#.#.#...#",
        "#.#####.#.#.#.#.#.#",
        "#....S#...#S#...#S#",
        "###################",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 10)
        self.add_args(run_args)


    def run(self):
        n = 0
        self._parse()
        debug_print(f"FOUND {len(self.regions)} REGIONS")
        #for r in self.regions:
        #    r.path(r.robots[0], r.shelters[0])
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n

    
    def _parse(self):
        self.regions = []

        region_input = []
        for line in self.input:
            if line:
                region_input.append(line)
                continue
            self.regions.append(Region(region_input))
            region_input = []

        # for final region
        if region_input:
            self.regions.append(Region(region_input))

