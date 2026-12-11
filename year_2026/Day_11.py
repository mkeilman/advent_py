import Day
from utils.debug import debug_print, debug_if

class AdventDay(Day.Base):

    ELSE_ACC = " else acc"

    TEST = [
        "acc = acc + 48 if acc < 460",
        "acc = 1538 - acc",
        "acc = 2109 - acc if acc > 1055",
        "acc = acc + 513",
        "acc = acc + -8 if acc > 1554",
        "acc = 3937 - acc",
        "acc = 4773 - acc if acc > 2385",
        "acc = acc + 1 if acc > 2380",
        "acc = 4765 - acc if acc < 2382",
        "acc = acc + -1 if acc < 2384",
        "acc = 4769 - acc if acc < 2385",
        "acc = acc + -359",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 11)
        self.args_parser.add_argument(
            "--init-val",
            type=int,
            help="initial accumulator value",
            default=2026,
            dest="init_val",
        )
        self.add_args(run_args)


    def run(self):
        n = 0
        n = self._run_program()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n
 

    # one could probably just directly execute the lines as
    # they are essentially valid python, but let's have a modicum
    # of opsec...
    def _run_program(self):
        import re

        leader = "acc = "
        acc = self.init_val
        for line in self.input:
            # strip fixed leading string
            p = line[line.index(leader) + len(leader):]
            p_vals = [int(x) for x in re.findall(r"(-?\d+)", p)]

            # at most 2 ints in the string; the 2nd one is always
            # a conditional value
            if "if" in p:
                cond_val = p_vals[-1]
                if "<" in p and acc >= cond_val:
                    #debug_print(f"ACC {acc} >= {cond_val}, skip")
                    continue
                if ">" in p and acc <= cond_val:
                    #debug_print(f"ACC {acc} <= {cond_val}, skip")
                    continue

            # line is of the form "acc = acc + <val>"
            if p.index("acc") == 0:
                #debug_print(f"ADDING {p_vals[0]}")
                acc += p_vals[0]
                #debug_print(f"NEW ACC {acc}")
                continue

            # line is of the form "acc = <val> +/- acc".
            sign = -int("-" in p)
            #debug_print(f"SETTING ACC TO {p_vals[0]} + {sign * acc}")
            acc = p_vals[0] + sign * acc
        return acc
