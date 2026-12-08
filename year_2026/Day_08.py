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
        self.add_args(run_args)


    def run(self):
        n = 0
        self._parse()
        debug_print(f"SEED {self.seed} START {self.start} LEN {self.length}")
        n = self._generate_psswd()
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


    def _generate_psswd(self):
        n = 1
        p = self.seed

        # can "forget" previous steps if this gets too long
        while len(p) < self.start + self.length:
            q = p[n - 1:2 * n -1]
            qr = q[::-1]
            p += qr
            n += 1
            #debug_print(f"Q {q} QR {qr} P {p}")

        return p[self.start - 1:self.start + self.length - 1]

    def _parse(self):
        sep = ": "
        sep_len = len(sep)
        line = self.input[0]
        self.seed = line[line.index(sep) + sep_len:]

        line = self.input[1]
        self.start = int(line[line.index(sep) + sep_len:])

        line = self.input[2]
        self.length = int(line[line.index(sep) + sep_len:])

 
