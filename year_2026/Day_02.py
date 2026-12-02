import Day
from utils.debug import debug_print, debug_if

class AdventDay(Day.Base):

    START = "r"

    TEST = [
        "roygbvroygbvroygbv"
    ]

    # these repeat as long as needed
    WAYPOINTS = "roygbv"


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 2)
        self.args_parser.add_argument(
            "--maximize-dist",
            action=argparse.BooleanOptionalAction,
            default=False,
            dest="maximize_dist",
        )
        self.add_args(run_args)


    def run(self):
        n = 0
        # input is single line
        self.program = self.input[0]
        n = self._travel_dist()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


    def _morph_program(self, waypoints, prog_step):
        # start looking at prog_step
        p = self.program[prog_step:]
        dists = [waypoints[1:].index(x) + 1 for x in p]
        max_dist = max(dists)
        waypoint = waypoints[max_dist]
        op_index = p.index(waypoint)
        #debug_print(f"{waypoints} DISTS {dists} MAX OP {waypoint} IDX {op_index} DIST {waypoints[1:].index(waypoint) + 1}")
        self.program = self.program[:prog_step] + waypoint + p[:op_index] + p[op_index + 1:]
        #debug_print(f"NEW PROG {self.program}")


    # for each loop, tack a copy of the waypoint "gene" on to the remaining waypoints.
    # that way we're guaranteed to find the next waypoint without a giant
    # string
    def _travel_dist(self):
        waypoints = 2 * AdventDay.WAYPOINTS[:]
        d = waypoints.index(AdventDay.START)
        #for op in self.program:
        #debug_print(f"INIT PROG {self.program}")
        for i in range(len(self.program)):
            if self.maximize_dist:
                self._morph_program(waypoints, i)
            
            #dists = [waypoints[1:].index(x) + 1 for x in self.program]
            #max_dist = max(dists)
            #waypoint = waypoints[max_dist]
            #op_index = self.program.index(waypoint) if self.maximize_dist else i
            #op = self.program[op_index]
            op = self.program[i]
            
            #debug_print(f"{waypoints} DISTS {dists} MAX OP {op} IDX {op_index} DIST {waypoints[1:].index(op) + 1}")
            #op = self.program[i]
            # start looking at the next position
            k = waypoints[1:].index(op) + 1
            #debug_print(f"CHECK {waypoints[1:]} MOVE TO {op}: DIST {k}")
            d += k
            waypoints = waypoints[k:] + AdventDay.WAYPOINTS[:]
            #if self.maximize_dist:
                # move the op with max dist to the beginning of the program
                # so it will no longer be considered
                #tmp = self.program[:]
                #self.program = op + self.program[:op_index] + self.program[op_index + 1:]
                #debug_print(f"NEW PROG {self.program}")
        return d

    
