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

    TRACE_OBSTRUCTION = "#"
    TRACE_VERT = "|"
    TRACE_HORIZ = "-"
    TRACE_BR = "F"
    TRACE_BL = "7"
    TRACE_AR = "L"
    TRACE_AL = "J"

    TRACES = {
        TRACE_OBSTRUCTION: ((0, 0), (0, 0)),
        TRACE_HORIZ: ((0, -1), (0, 1)),
        TRACE_VERT: ((-1, 0), (1, 0)),
        TRACE_BR: ((0, 1), (1, 0)),
        TRACE_BL: ((1, 0), (0, -1)),
        TRACE_AR: ((-1, 0), (0, 1)),
        TRACE_AL: ((-1, 0), (0, -1)),
    }


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 9)
        self.add_args(run_args)


    def print_input(self):
        for r in self.input:
            debug_print(r)


    def run(self):
        n = 0
        self._parse()
        #self._fill_corners()
        self._repair()
        self.print_input()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n

    # if corner traces are damaged, they can be filled in immediately
    def _fill_corners(self):
        if self.input[0][0] == AdventDay.DAMAGED:
            self.input[0] = AdventDay.TRACE_BR + self.input[0][1:]
        if self.input[0][-1] == AdventDay.DAMAGED:
            self.input[0] = self.input[0][:-1] + AdventDay.TRACE_BL
        if self.input[-1][0] == AdventDay.DAMAGED:
            self.input[-1] = AdventDay.TRACE_AR + self.input[-1][1:]
        if self.input[-1][-1] == AdventDay.DAMAGED:
            self.input[-1] = self.input[-1][:-1] + AdventDay.TRACE_AL


    def _input_at(self, coord):
        return self.input[coord[0]][coord[1]]


    def _parse(self):
        self.grid = Day.Grid.grid_of_size(len(self.input), len(self.input[0]))
        self.valid_traces = self._valid_traces()
 

    def _repair(self):
        num_repairs = 0

        # loop through remaining undamaged traces
        for coord in [x for x in self.grid.flat_array if self._input_at(x) == AdventDay.DAMAGED]:
            # if there is only one valid trace for this position, assign it and
            # keep going
            v = self._valid_traces_at(coord)
            debug_print(f"VALID AT {coord} {v}")
            if len(v) == 1:
                debug_print(f"REPL AT {coord}")
                self._set_trace_at(coord, v[0])
                continue
            n = self.grid.neighborhood(coord)
            #for c in n:
            #    pass
            
        return num_repairs


    def _set_trace_at(self, coord, trace):
        s = self.input[coord[0]]
        self.input[coord[0]] = s[:coord[1]] + trace + s[coord[1] + 1:]

    # based purely on geometry, not trace arrangement
    def _valid_traces_at(self, coord):
        valid_traces = []
        n = self.grid.neighborhood(coord)
        for t in AdventDay.TRACES:
            tc0 = Day.Grid.add(coord, AdventDay.TRACES[t][0])
            tc1 = Day.Grid.add(coord, AdventDay.TRACES[t][1])
            debug_print(f"C {coord} N {n} T {t} TC0 {tc0} TC1 {tc1}")
            if tc0 in n and tc1 in n:
                valid_traces.append(t)
        return valid_traces

    
    def _valid_traces(self):
        valid_traces = []
        for coord in self.grid.flat_array:
            valid_traces.append(self._valid_traces_at(coord))

        return valid_traces
    