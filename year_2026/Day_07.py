import Day
from utils.debug import debug_print, debug_if


class ShovelFinder:

    SHOVEL = "SHOVEL"

    def __init__(self, instructions):
        self.instructions = instructions
        self.vars = self._get_variables()
        #debug_print(f"VARS {self.vars}")
        self.matrix, self.rhs = self._build_matrix()


    def solve_matrix(self):
        from numpy import linalg

        return linalg.solve(self.matrix, self.rhs)


    def _build_matrix(self):
        import re
        from utils import collectionutils

        matrix = []
        rhs = []
        coord_regex = r"-?\d+"
        skip = self._lines_to_skip(self.instructions)
        for i, line in enumerate(self.instructions):
            if i in skip:
                continue
            row = len(self.vars) * [0]
            v_indices = [self.vars.index(x) for x in self._vars_in_line(line)]
            coords = [int(x) for x in re.findall(coord_regex, line)]

            # always a coefficient of 1 for the lhs variable
            row[v_indices[0]] = 1

            # indicates assignment of a coordinate to a variable
            if "at" in line:
                rhs.append(coords)

            # indicates addition of a coordinate to a variable
            if "from" in line:
                row[v_indices[1]] = -1
                rhs.append(coords)

            # indicates the variable is the average of the other 
            # two variables
            if "between" in line:
                row[v_indices[1]] = -0.5
                row[v_indices[2]] = -0.5
                rhs.append([0, 0])

            matrix.append(row)
    
        return matrix, rhs

    def _lines_to_skip(self, equations):

        skip = []

        for i in range(len(equations)):
            r = self._vars_in_line(equations[i])
            b = [x in self.vars for x in r]
            #debug_print(f"VAR OVERLAP IN {r}: {b}")
            if not any([x in self.vars for x in r]):
                #debug_print(f"WILL SKIP {r}")
                skip.append(i)
        #debug_print(f"SKIP ROWS {skip}")
        return skip


    # find vars that have a connection to SHOVEL
    def _follow_connections(self, equations, exclusions=None, start=SHOVEL):
        c = []
        ex = [] if exclusions is None else exclusions

        conn = [x for x in equations if start in x and x not in ex]
        if not conn:
            return []
        for k in conn:
            c.extend(k)
            ex.append(k)
            for j in [x for x in k if x != start]:
                c.extend(self._follow_connections(equations, exclusions=ex, start=j))
        return c


    def _get_variables(self):

        eqs = []
        for line in self.instructions:
            eqs.append(self._vars_in_line(line))

        return sorted(list(set(self._follow_connections(eqs))))


    def _vars_in_line(self, line):
        import re

        return re.findall(r"[A-Z]+", line)
        


class AdventDay(Day.Base):

    SHOVEL = "SHOVEL"

    TEST = [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 7)
        self.add_args(run_args)


    def run(self):
        n = 0
        finder = ShovelFinder(self.input)
        #debug_print(f"VARS {finder.vars}")
        debug_print(f"MATRIX {len(finder.matrix)} x {len(finder.matrix[0])}")
        #debug_print(f"RHS {finder.rhs}")
        sln = finder.solve_matrix()

        # the solved coordinates is a numpy array
        s = list(sln[finder.vars.index(ShovelFinder.SHOVEL)])
        n = ",".join([str(int(x)) for x in s])
        debug_print(f"SHOVEL AT {s}")
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n
 
