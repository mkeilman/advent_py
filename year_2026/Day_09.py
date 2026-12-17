import Day
from Grid import Grid
from utils.debug import debug_print, debug_if
from utils import stringutils

class AdventDay(Day.Base):

    DAMAGED = "."

    TEST = [
        "...#..",
        "......",
        "F...F.",
        "L..7..",
        "......",
        "...#..",
    ]

    TEST_SOLVED = [
        "F-7#F7",
        "L.....",
        "F..JF.",
        "L..7..",
        "F.....",
        "L-J#LJ",
    ]

    TEST_LARGE = [
        "..........",
        ".|.F..|...",
        "..|....-..",
        "...L.F-..J",
        "L...#...-.",
        ".....-...|",
        "..7#L..|..",
        "|.........",
        "..||..-.-.",
        "..........",
    ]

    TRACE_OBSTRUCTION = "#"
    TRACE_VERT = "|"
    TRACE_HORIZ = "-"
    TRACE_BR = "F"
    TRACE_BL = "7"
    TRACE_AR = "L"
    TRACE_AL = "J"

    TRACES = {
        TRACE_OBSTRUCTION: {
            "connections": ((0, 0), (0, 0)),
            "time": None,
        },
        TRACE_HORIZ: {
            "connections": ((0, -1), (0, 1)),
            "time": 3,
        },
        TRACE_VERT: {
            "connections": ((-1, 0), (1, 0)),
            "time": 2,
        },
        TRACE_BR: {
            "connections": ((0, 1), (1, 0)),
            "time": 5,
        },
        TRACE_BL: {
            "connections": ((1, 0), (0, -1)),
            "time": 7,
        },
        TRACE_AR: {
            "connections": ((-1, 0), (0, 1)),
            "time": 11,
        },
        TRACE_AL: {
            "connections": ((-1, 0), (0, -1)),
            "time": 13,
        },
    }

    TRACE_FLIP_MAP = {
        "h": {
            TRACE_BR: TRACE_BL,
            TRACE_BL: TRACE_BR,
            TRACE_AR: TRACE_AL,
            TRACE_AL: TRACE_AR,
        },
        "v": {
            TRACE_BR: TRACE_AR,
            TRACE_BL: TRACE_AL,
            TRACE_AR: TRACE_BR,
            TRACE_AL: TRACE_BL,
        },
    }


    def _can_reach(self, coord1, trace, coord2): 
        # if trace is damaged, we can connect if geometrically connected
        if trace == AdventDay.DAMAGED:
            return coord2 in self.grid.neighborhood(coord1)
        t = AdventDay.TRACES[trace]["connections"]
        return any([Grid.add(coord1, t[i]) == coord2 for i in range(len(t))])


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 9)
        self.add_args(run_args)


    def print_input(self):
        stringutils.print_str_arr(self.input)
        debug_print("")


    def run(self):
        from utils import mathutils

        n = 0
        #self.input = AdventDay.TEST_LARGE
        self._parse()
        #self.print_input()
        r = self._repair()
        debug_print(f"MADE {r} REPAIRS")
        #self.print_input()
        while r > 0:
            r = self._repair()
            debug_print(f"MADE {r} REPAIRS")
            #self.print_input()
        self.print_input()
        #stringutils.print_str_arr(self._flip_input("h"))
        #debug_print("")
        #stringutils.print_str_arr(self._flip_input("v"))
        n = mathutils.sum([self._print_time(x) for x in self.grid.flat_array])

        self._follow_circuit()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n

    def _flip_input(self, direction):
        flipped = []
        for line in self.input:
            for i in range(len(line)):
                c = line[i]
                if c in AdventDay.TRACE_FLIP_MAP[direction]:
                    line = line[:i] + AdventDay.TRACE_FLIP_MAP[direction][c] + line[i + 1:]
            flipped.append(line)

        if direction == "h":
            flipped = [x[::-1] for x in flipped]
        if direction == "v":
            flipped = flipped[::-1]
        return flipped


    #def _follow_circuit(self, board=None, curr_circuit=None, depth=0):
    def _follow_circuit(self):

        #b = self.input[:] if board is None else board
        num_repairs = 0

        # start at the top left corner
        start = self.grid.corners[0]

        circuit = [start] #if curr_circuit is None else curr_circuit

        #debug_print(f"START AT {start}")

        # start following - pick a direction
        next = None

        # breaker
        i = 1
        max = 15
        while next != start and i < max:
            prev = circuit[-1]
            n = [x for x in self._reachable_neighbors(prev) if x not in circuit]
            #debug_print(f"CAN GO FROM {prev} TO {n}")

            # doesn't matter which way since it's a loop (???)
            next = n[0]
            
            debug_print(f"PREV {prev} NEXT {next} C {circuit}")
            nt = self.input_at(next)
            #nt = Day.Base.token_at(b, next)
            if nt == AdventDay.DAMAGED:
                #i += 1
                #continue
                v = [x for x in self._valid_traces_at(next) if self._can_reach(next, x, prev)]
                #n = self._reachable_neighbors(next)
                debug_print(f"CHECK {v}")
                # repair if possible
                #break
                self._repair_trace_at(next, v[0])
                self.print_input()
                #continue
            # onward
            circuit.append(next)
            i += 1

        return circuit
        


    def _neighbors_with_traces(self, coord):
        return [x for x in self.grid.neighborhood(coord) if self.input_at(x) in AdventDay.TRACES]

    
    def _parse(self):
        self.grid = Grid.grid_of_size(len(self.input), len(self.input[0]))
        self.valid_traces = self._valid_traces()

 
    def _print_time(self, coord):
        t = self.input_at(coord)
        if t == AdventDay.DAMAGED or t == AdventDay.TRACE_OBSTRUCTION:
            return 0

        return AdventDay.TRACES[t]["time"] * (1 + coord[0] + 1000 * coord[1])


    def _reachable_neighbors(self, coord):
        t = self.input_at(coord)
        return [x for x in self.grid.neighborhood(coord) if self._can_reach(coord, t, x)]

    
    def _repair(self):
        num_repairs = 0

        # loop through remaining undamaged traces
        for coord in [x for x in self.grid.flat_array if self.input_at(x) == AdventDay.DAMAGED]:
            
            v = self._valid_traces_at(coord)

            # if there is only one valid trace for this position, assign it and
            # keep going
            if len(v) == 1:
                self._repair_trace_at(coord, v[0])
                num_repairs += 1
                continue

            n = self.grid.neighborhood(coord)

            # skip damaged neighbors, which provide no information
            for c in [x for x in n if self.input_at(x) != AdventDay.DAMAGED]:
                nt = self.input_at(c)

                # if this neighbor is an obstruction, or has a trace that
                # cannot connect here, remove the traces that 
                # can lead there
                if nt == AdventDay.TRACE_OBSTRUCTION or not self._can_reach(c, nt, coord):
                    v = [x for x in v if not self._can_reach(coord, x, c)]
                    continue

                # the remaining traces are valid if they go other ways
                v = [t for t in v if self._can_reach(coord, t, c)]

            if len(v) == 1:
                self._repair_trace_at(coord, v[0])
                num_repairs += 1
                continue
            
        return num_repairs


    def _repair_trace_at(self, coord, trace):
        self.set_input_value_at(coord, trace)


    # based purely on geometry, not trace arrangement
    def _valid_traces_at(self, coord):
        valid_traces = []
        n = self.grid.neighborhood(coord)

        # only traces that can connect to a neighbor are valid
        for t in AdventDay.TRACES:
            tc0 = Grid.add(coord, AdventDay.TRACES[t]["connections"][0])
            tc1 = Grid.add(coord, AdventDay.TRACES[t]["connections"][1])
            if tc0 in n and tc1 in n:
                valid_traces.append(t)
        return valid_traces

    
    def _valid_traces(self):
        valid_traces = []
        for coord in self.grid.flat_array:
            valid_traces.append(self._valid_traces_at(coord))

        return valid_traces
    