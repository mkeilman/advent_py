import Day
from utils.debug import debug_print, debug_if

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


    def _can_reach(self, coord1, trace, coord2): 
        # if trace is damaged, we can connect if geometrically connected
        if trace == AdventDay.DAMAGED:
            return coord2 in self.grid.neighborhood(coord1)
        t = AdventDay.TRACES[trace]["connections"]
        return any([Day.Grid.add(coord1, t[i]) == coord2 for i in range(len(t))])


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 9)
        self.add_args(run_args)


    def print_input(self):
        for r in self.input:
            debug_print(r)
        debug_print("")


    def run(self):
        from utils import mathutils

        n = 0
        #self.input = AdventDay.TEST_SOLVED
        self._parse()
        #self.print_input()
        r = self._repair()
        debug_print(f"MADE {r} REPAIRS")
        self.print_input()
        while r > 0:
            r = self._repair()
            debug_print(f"MADE {r} REPAIRS")
            self.print_input()
        self.print_input()
        debug_print(f"DONE")
        n = mathutils.sum([self._print_time(x) for x in self.grid.flat_array])
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


    def _input_at(self, coord):
        return self.input[coord[0]][coord[1]]


    def _parse(self):
        self.grid = Day.Grid.grid_of_size(len(self.input), len(self.input[0]))
        self.valid_traces = self._valid_traces()

 
    def _print_time(self, coord):
        t = self._input_at(coord)
        if t == AdventDay.DAMAGED or t == AdventDay.TRACE_OBSTRUCTION:
            return 0

        return AdventDay.TRACES[t]["time"] * (1 + coord[0] + 1000 * coord[1])


    def _repair(self):
        num_repairs = 0

        # loop through remaining undamaged traces
        for coord in [x for x in self.grid.flat_array if self._input_at(x) == AdventDay.DAMAGED]:
            # if there is only one valid trace for this position, assign it and
            # keep going
            v = self._valid_traces_at(coord)
            debug_print(f"CHECK {coord}: {v}")
            if len(v) == 1:
                self._repair_trace_at(coord, v[0])
                num_repairs += 1
                continue

            n = self.grid.neighborhood(coord)
            valid_set = set(v)
            for c in n:
                nt = self._input_at(c)
                debug_print(f"  N {c} of {coord}")
                # if this neighbor is damaged, it gives no clues; move to the next
                if nt == AdventDay.DAMAGED:
                    #debug_print(f"N {c} OF {coord} IS DAMAGED")
                    continue

                # if this neighbor is an obstruction, remove the traces that 
                # can lead there
                if nt == AdventDay.TRACE_OBSTRUCTION:
                    #debug_print(f"N {c} OF {coord} IS OBSTR")
                    v = [x for x in v if not self._can_reach(coord, x, c)]
                    continue

                n_set = set()
                # this neighbor is a connector; traces must be able to connect to this coord
                # AND go the other way
                debug_print(f" N {c} of {coord} IS CONNECTOR: {nt}")
                #v = [x for x in v if not self._can_reach(coord, x, c) or not self._can_reach(c, x, coord)]
                for t in v:
                    if self._can_reach(coord, t, c) and self._can_reach(c, nt, coord):
                        debug_print(f" {c} {nt} <-> {t} {coord}")
                        n_set.add(t)

                if n_set:
                    valid_set = valid_set.intersection(n_set)

            debug_print(f"NEW VALID AT {coord} {v} VS SET {valid_set}")
            if len(v) == 1:
                self._repair_trace_at(coord, v[0])
                num_repairs += 1
                continue

            if len(valid_set) == 1:
                self._repair_trace_at(coord, list(valid_set)[0])
                num_repairs += 1
            
        return num_repairs


    def _repair_trace_at(self, coord, trace):
        s = self.input[coord[0]]
        self.input[coord[0]] = s[:coord[1]] + trace + s[coord[1] + 1:]


    # based purely on geometry, not trace arrangement
    def _valid_traces_at(self, coord):
        valid_traces = []
        n = self.grid.neighborhood(coord)

        # only traces that can connect to a neighbor are valid
        for t in AdventDay.TRACES:
            tc0 = Day.Grid.add(coord, AdventDay.TRACES[t]["connections"][0])
            tc1 = Day.Grid.add(coord, AdventDay.TRACES[t]["connections"][1])
            if tc0 in n and tc1 in n:
                valid_traces.append(t)
        return valid_traces

    
    def _valid_traces(self):
        valid_traces = []
        for coord in self.grid.flat_array:
            valid_traces.append(self._valid_traces_at(coord))

        return valid_traces
    