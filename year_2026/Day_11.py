import Day
from utils.debug import debug_print, debug_if

import operator

class AdventDay(Day.Base):

    COND_SKIP_OPS = {
        "<": operator.lt,
        ">": operator.gt,
        "NA": lambda x, y: False
    }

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


    def _invert_program(self):
        pass

    def _parse_line(self, line):
        import operator
        import re

        leader = "acc = "

        # strip fixed leading string
        p = line[line.index(leader) + len(leader):]
        p_vals = [int(x) for x in re.findall(r"(-?\d+)", p)]

        # line is of the form "acc = acc + <val>";
        # otherwise line is of the form "acc = <val> +/- acc"
        add_to_acc = p.index("acc") == 0
        acc_sign = -int("-" in p)

        m = re.findall(r"([<>])", line) or ["NA"]

        cond_skip_op = AdventDay.COND_SKIP_OPS.get(m[0])
        #cond_skip_op = operator.ge if "<" in p else (operator.le if ">" in p else None)
            
        # at most 2 ints in the string; the 2nd one is always
        # a conditional value

        return p_vals, add_to_acc, acc_sign, cond_skip_op


    # one could probably just directly execute the lines as
    # they are essentially valid python, but let's have a modicum
    # of devsec...
    def _run_program(self, invert=False):
        
        import re
        
        acc = self.init_val
        for line in self.input:
            p_vals, add_to_acc, acc_sign, cond_op = self._parse_line(line)
            
            if len(p_vals) > 1:
                cond_val = p_vals[-1]
                if not cond_op(acc, cond_val):
                    continue

            if add_to_acc:
                acc += p_vals[0]
                continue
            
            acc = p_vals[0] + acc_sign * acc
        return acc

