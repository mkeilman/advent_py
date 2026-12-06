import Day
from utils.debug import debug_print, debug_if

class AdventDay(Day.Base):

    COLORS = [
        "r",
        "o",
        "y",
        "g",
        "b",
        "v",
    ]

    # don't need too many
    PRIMES = [
        2, 3, 5, 7, 11, 13, 17, 19
    ]

    #TEST = [
    #    "rgbrgbrgbr",
    #    "?rv",
    #    "o??v???y",
    #    "??bg?v??",
    #    "??b?????",
    #    "???",
    #]

    TEST = [
        "rro??",
        "?g",
        "?g???",
        "??r?????",
        "??g?",
        "??",
        "yy?v?o",
        "???v",
        "b?g??",
        "?y??v?or",
        "????r?o",
        "??",
        "?????",
        "?r??v?r",
    ]

    UNKNOWN = "?"


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 4)
        self.args_parser.add_argument(
            "--join-lines",
            action=argparse.BooleanOptionalAction,
            default=False,
            dest="join_lines",
        )
        self.add_args(run_args)


    def run(self):
        n = 0
        self._parse()
        if self.join_lines:
            self.input = ["".join(self.input)]
            debug_print(f"JOINED INPUT {self.input}")
        for code in self.input:
            n += self._min_block_len(code)

        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


    # assumes all replacements have been made??
    def _find_repeating_block(self, code):
        for i in range(len(code)):
            block = code[:i + 1]
            repeat = (len(code) // len(block))
            if ((repeat + 1) * block)[:len(code)] == code:
                return block
        return ""

    def _min_block_len(self, code):
        import math
        from utils import stringutils

        # we need only consider the colors already in the code; adding
        # others can only increase the number of prints
        colors = list(set([x for x in code if x != AdventDay.UNKNOWN]))
        base = len(colors)
        # if 0 or 1 colors in the code, can repeat a single color
        if base < 2:
            return 1

        unknowns = stringutils.indices(AdventDay.UNKNOWN, code)
        exp = len(unknowns)
        # numbers in base "num colors"
        # no subs to make, can find the block immediately
        if not exp:
            return len(self._find_repeating_block(code))

        num_subs = int(math.pow(base, exp))
        base_digits = [pow(base, i) for i in range(exp)]
        #debug_print(f"CODE {code} COLORS {colors} UNK AT {unknowns}; UP TO {num_subs} SUBS {base_digits}")
        # at most will have to print every color
        min_len = len(code)
        min_block = code

        # completely impractical for large numbers
        for i in range(num_subs):
            inds = [(i // x) % base for x in base_digits]
            repl = [colors[x] for x in inds]
            #debug_print(f"INDS FOR {i}: {inds} COLORS: {repl}")
            repl_code = code[:]
            for j, x in enumerate(unknowns):
                repl_code = repl_code[:x] + repl[j] + repl_code[x + 1:]
            #debug_print(f"REPLACED CODE {repl_code}")
            b = self._find_repeating_block(repl_code)
            #debug_print(f"REPLACED CODE {repl_code} BLOCK {b}")
            if len(b) < min_len:
                min_len = len(b)
                min_block = b
            min_len = min(min_len, len(b))
        debug_print(f"MIN BLOCK {min_block} LEN {min_len}")
        return min_len


    def _parse(self):
        self.max_replacements = [x.count(AdventDay.UNKNOWN) for x in self.input]
        #debug_print(f"MAX R {self.max_replacements}")
