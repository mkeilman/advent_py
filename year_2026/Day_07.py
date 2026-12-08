import Day
from utils.debug import debug_print, debug_if


class ShovelFinder:

    SHOVEL = "SHOVEL"

    def __init__(self, instructions):
        self.instructions = instructions
        self.var_freqs = self._var_freqs()
        debug_print(f"VAR OCCURANCES {self.var_freqs}")
        self.vars = self._get_variables()
        #debug_print(f"VARS {self.vars}")
        self.matrix, self.rhs = self._build_matrix()


    def solve_matrix(self):
        from numpy import linalg

        return linalg.solve(self.matrix, self.rhs)


    def _build_matrix(self):
        import re

        d = dict()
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

    # when building the matrix, skip lines that
    # do not contain any of the variables connected to the
    # target var
    def _lines_to_skip(self, equations):

        skip = []

        for i in range(len(equations)):
            r = self._vars_in_line(equations[i])
            if not any([x in self.vars for x in r]):
                skip.append(i)
        return skip


    def find_x_in_solution(self, sln):
        import operator

        s_min_x = min([x[0] for x in sln])
        s_min_y = min([x[1] for x in sln])
        s_max_x = max([x[0] for x in sln])
        s_max_y = max([x[1] for x in sln])

        sz_x = abs(s_max_x - s_min_x)
        sz_y = abs(s_max_y - s_min_y)

        debug_print(f"SLN RANGE X {s_min_x}-{s_max_x} ({sz_x}) Y {s_min_y}-{s_max_y} ({sz_y})")

        x_x = s_min_x + sz_x / 2
        x_y = s_min_y + sz_y / 2
        debug_print(f"SLN 'X'? {x_x},{x_y}")

        #num_bins = 32
        #bx = sz_x / num_bins
        #by = sz_y / num_bins
        #for i in range(num_bins):
        #    dx = (s_min_x + i * bx, s_min_x + (i + 1) * bx)
        #    s = ""
        #    for j in range(num_bins):
        #        dy = (s_min_y + j * by, s_min_y + (j + 1) * by)
        #        s += "o" if any([dx[0] <= x[0] <= dx[1] and dy[0] <= x[1] <= dy[1] for x in sln_sorted]) else "."
        #    debug_print(s)


    # find vars that have a connection to SHOVEL
    def _follow_connections(self, equations, exclude_rows=None, start=SHOVEL):
        c = []
        ex = [] if exclude_rows is None else exclude_rows

        conn = [x for x in equations if start in x and x not in ex]
        if not conn:
            return []
        for k in conn:
            c.extend(k)
            ex.append(k)
            for j in [x for x in k if x != start]:
                c.extend(self._follow_connections(equations, exclude_rows=ex, start=j))
        return c

    def _var_freqs(self):
        d = dict()
        for line in self.instructions:
            for var in self._vars_in_line(line):
                if var not in d:
                    d[var] = 0
                d[var] += 1
        return d


    def _all_vars(self):
        v = set()
        d = dict()
        for line in self.instructions:
            vv = self._vars_in_line(line)
            for var in vv:
                if var not in d:
                    d[var] = 0
                d[var] += 1
            v.update(vv)

        #debug_print(f"VAR OCCURANCES {d}")
        return sorted(list(v))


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
        debug_print(f"MATRIX SZ {len(finder.matrix)} x {len(finder.matrix[0])}")
        sln = finder.solve_matrix()

        finder.find_x_in_solution(sln)
        #for v in finder.vars:
        #    debug_print(f"V {v} AT {sln[finder.vars.index(v)]}")

        # the solved coordinates is a numpy array
        s = list(sln[finder.vars.index(ShovelFinder.SHOVEL)])
        n = ",".join([str(int(x)) for x in s])
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n
 
