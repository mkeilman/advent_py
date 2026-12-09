import Day
from utils.debug import debug_print, debug_if

class AdventDay(Day.Base):

    TEST = [
        "Seed: abcde",
        "Password start: 60",
        "Password length: 8",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 8)
        self.args_parser.add_argument(
            "--start-offset",
            type=int,
            help="offset to psswd start",
            default=0,
            dest="start_offset",
        )
        self.add_args(run_args)


    def run(self):
        n = 0
        self._parse()
        debug_print(f"SEED {self.seed} START {self.start} LEN {self.length}")
        n = self._generate_psswd()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


    def _generate_psswd(self):
        # 100000000000000 = 10^14
        # way too big to loop
        n = 1
        p = self.seed
        l = len(p)

        # can "forget" previous steps if this gets too long
        # we add i for every loop, so the total length grows by i(i + 1) / 2
        #while len(p) < self.start + self.length:
        while l < self.start + self.length:
            #p += p[n - 1:2 * n -1][::-1]
            section = p[:n]
            rev_sec = section[::-1]
            p += rev_sec
            #debug_print(f"{n} APPENDING {section} REVERSED: {rev_sec} -> {p}")
            #debug_print(f"{n} TRIMMING {p[0]}")
            # don't need leading char
            p = p[1:]
            #debug_print(f"{n} TRIMMED P {p}")
            l = len(self.seed) + (n * (n + 1)) // 2
            n += 1
            
            #l = len(self.seed) + (n * (n + 1)) // 2
            
        #return p[self.start - 1:self.start + self.length - 1]
        # removed n chars
        debug_print(f"NEW START {self.start - n} LEN {len(p)}")
        return p[self.start - n:self.start - n + self.length]

    def _parse(self):
        sep = ": "
        sep_len = len(sep)
        line = self.input[0]
        self.seed = line[line.index(sep) + sep_len:]

        line = self.input[1]
        self.start = int(line[line.index(sep) + sep_len:]) + self.start_offset

        line = self.input[2]
        self.length = int(line[line.index(sep) + sep_len:])

 