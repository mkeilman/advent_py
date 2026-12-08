import Day
from utils.debug import debug_print, debug_if


class ShovelFinder:

    SHOVEL = "SHOVEL"

    def __init__(self, instructions):
        self.instructions = instructions
        self.vars = self._get_variables()
        debug_print(f"VARS {self.vars}")
        self.matrix, self.rhs = self._build_matrix()


    def solve_matrix(self):
        from numpy import linalg

        return linalg.solve(self.matrix, self.rhs)


    def _build_matrix(self):
        import re
        from utils import collectionutils

        matrix = []
        #ind_rows = []
        rhs = []
        variable_regex = r"[A-Z]+"
        coord_regex = r"-?\d+"
        skip = self._lines_to_skip(self.instructions)
        for i, line in enumerate(self.instructions):
            if i in skip:
                continue
            row = len(self.vars) * [0]
            v_indices = [self.vars.index(x) for x in re.findall(variable_regex, line)]
            #ind_rows.append(v_indices)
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

        # there are "dummy" rows that refer to variables not
        # referenced anywhere else
        #debug_print(f"IND ROWS {ind_rows}")
        #to_del = []
        #for i in range(len(matrix) - 1, 0, -1):
        #    inds = ind_rows[i]
        #    other_inds = collectionutils.flatten([x for j, x in enumerate(ind_rows) if j != i])
        #    #debug_print(f"CHECK {inds} IN OTHER ROWS {other_inds}")
        #    if not any([x in other_inds for x in inds]):
        #        debug_print(f"ISOLATED VARS AT {i}: {inds}")
        #        # strip the row and the elements at the isolated indices
        #        del matrix[i]
        #        del rhs[i]
        #        to_del.extend(inds)
        #to_del.sort(reverse=True)

        #for row in matrix:
        #    for i in to_del:
        #        del row[i]
    
        return matrix, rhs

    def _lines_to_skip(self, equations):
        from utils import collectionutils

        skip = []
        # go backwards so we can delete safely
        #for i in range(len(equations) - 1, 0, -1):
        #    row_vars = equations[i]
        #    other_vars = collectionutils.flatten([x for j, x in enumerate(equations) if j != i])
        #    #debug_print(f"CHECK {row_vars} IN OTHER ROWS {other_vars}")
        #    if not any([x in other_vars for x in row_vars]):
        #        debug_print(f"ISOLATED VARS AT {i}: {row_vars}")
        #        del equations[i]
        #        skip.append(i)

        # find vars that have no connection to SHOVEL
        #c = list(set(self._follow_connections(equations)))
        #debug_print(f"CONN TO SHOVEL {c}")
        for i in range(len(equations)):
            r = equations[i]
            if not any([x in self.vars for x in r]):
                skip.append(i)
        debug_print(f"WILL SKIP {skip}")
        return skip

    def _follow_connections(self, equations, exclusions=None, start=SHOVEL):
        c = []
        ex = [] if exclusions is None else exclusions
        #debug_print(f"EXCLUDE {ex}")


        conn = [x for x in equations if start in x and x not in ex]
        #debug_print(f"CONN {start} -> {conn}")
        if not conn:
            return []
        #c.extend(conn)
        for k in conn:
            c.extend(k)
            ex.append(k)
            for j in [x for x in k if x != start]:
                #debug_print(f"CHECK {j}")
                c.extend(self._follow_connections(equations, exclusions=ex, start=j))
        return c


    def _get_variables(self):
        import re
        from utils import collectionutils

        eqs = []
        variable_regex = r"[A-Z]+"
        for line in self.instructions:
            eqs.append(re.findall(variable_regex, line))

        

        #self.skip = 
        #debug_print(f"CLEANED EQS {eqs}")

        # sort the variable names for readability
        #return sorted(list(v))
        #return sorted(list(set(collectionutils.flatten(eqs))))
        return sorted(list(set(self._follow_connections(eqs))))
        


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
        debug_print(f"VARS {finder.vars}")
        debug_print(f"MATRIX {len(finder.matrix)} x {len(finder.matrix[0])}")
        #debug_print(f"RHS {finder.rhs}")
        sln = finder.solve_matrix()
        debug_print(f"SHOVEL AT {sln[finder.vars.index("SHOVEL")]}")
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n
 
