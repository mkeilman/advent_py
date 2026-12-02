import Day
from utils.debug import debug_print, debug_if

class AdventDay(Day.Base):

    START = "r"

    TEST = [
        "vvvvvv"
    ]

    # these repeat as long as needed
    WAYPOINTS = "roygbv"


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 2)
        self.add_args(run_args)


    def run(self):
        n = 0
        # input is single line
        self.program = self.input[0]
        n = self._travel_dist()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n

    # for each loop, tack on a copy of the waypoint "gene".
    # that way we're guaranteed to find the next waypoint
    def _travel_dist(self):
        waypoints = 2 * AdventDay.WAYPOINTS[:]
        d = waypoints.index(AdventDay.START)
        for op in self.program:
            # start looking at the next position
            k = waypoints[1:].index(op) + 1
            #debug_print(f"CHECK {waypoints[1:]} MOVE TO {op}: DIST {k}")
            d += k
            waypoints = waypoints[k:] + AdventDay.WAYPOINTS[:]
        return d
