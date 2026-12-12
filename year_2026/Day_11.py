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

    # this is equivalent to a single equation of the form
    # y = +/- x + b, where the intercept is discontinuous (at least 1, at most 2^<num "ifs">)
    # the final slope is the product of all the constituant slopes.
    #
    # for example the first three rows translate to:
    #     x < 460:
    #     y = x + 48
    #     w = 1538 - y
    #  -> w = -x + 1490
    #    
    #    w > 1055
    # -> x < 435:
    #        v = 2109 - w
    #     -> v = x + 619
    #
    #    x >= 435:
    #        v = w
    #     -> v = -x + 1490
    #
    #     x >= 460:
    #     y = x
    #     w = 1538 - y
    #  -> w = -x + 1538
    #    
    #    w > 1055:
    # -> x < 483
    #    v = 2109 - w
    # -> v = x + 561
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
        self.args_parser.add_argument(
            "--do-invert",
            action=argparse.BooleanOptionalAction,
            help="inverts the program order",
            default=False,
            dest="do_invert",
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
            
        # at most 2 ints in the string; the 2nd one is always
        # a conditional value

        return p_vals, add_to_acc, acc_sign, cond_skip_op


    # one could probably just directly execute the lines as
    # they are essentially valid python, but let's have a modicum
    # of devsec...
    def _run_program(self, invert=False):
        import math
        acc = self.init_val
        invert_sign = 1 - 2 * int(invert)
        cond_vals = []
        for line in (self.input[::-1] if self.do_invert else self.input):
            p_vals, add_to_acc, acc_sign, cond_op = self._parse_line(line)
            
            if len(p_vals) > 1:
                cond_val = p_vals[-1]
                cond_vals.append(cond_val)
                if not cond_op(acc, cond_val):
                    continue

            if add_to_acc:
                acc += invert_sign * p_vals[0]
                continue
            
            acc = p_vals[0] + invert_sign * acc_sign * acc

        min_cond = min(cond_vals)
        max_cond = max(cond_vals)
        debug_print(f"COND VALS {cond_vals} N {len(cond_vals)} MAX DISCONS {math.pow(2, len(cond_vals))} MIN {min_cond} MAX {max_cond}")
        return acc

