import Day
from utils.debug import debug_print, debug_if

class Microwave:

    # increases string size
    def append(self, y):
        return lambda x: y if x == "0" else (x + y if len(x + y) < self.max_display else x)

    # can only shorten a string
    def div(self, y):
        return lambda x: str(int(x) // int(y))

    def mult(self, y):
        return lambda x: str(int(x) * int(y)) if len(str(int(x) * int(y))) <= self.max_display else x

    # does not change string size
    def swap(self, a, b):
        return lambda y: y.replace(a, b)

     # can increase string size
    def to_octal(self, y):
        return oct(int(y))[2:] if len(oct(int(y))[2:]) <= self.max_display else y

    # can only shorten a string
    def trim(self, y):
        return y[:-1] if len(y) > 1 else "0"
        
    
    def __init__(self, button_str, max_display=4):
        import math

        self._parse_buttons(button_str)
        self.max_display = max_display
        # all possible display values
        self.domain = range(int(math.pow(10, self.max_display)))
        self.reset()

    def int_val(self):
        return int(self.val)

    
    def press(self, b):
        self.val = self.buttons[b](self.val)


    def reset(self):
        self.val = "0"


    def _parse_buttons(self, button_str):
        self.buttons = dict()
        for b in button_str.split():
            x = b.replace("[", "").replace("]", "")
            noop = lambda y: y

            if x.isdigit():
                self.buttons[b] = self.append(x)
                continue

            # strip the leading "0o"
            if x == "oct":
                self.buttons[b] = self.to_octal
                continue

            if x == "bksp":
                self.buttons[b] = self.trim
                continue

            if x[0] == "*":
                self.buttons[b] = self.mult(x[1])
                continue
 
            if x[0] == "/":
                self.buttons[b] = self.div(x[1])
                continue

            if "->" in x:
                self.buttons[b] = self.swap(x[0], x[-1])
                continue

            self.buttons[b] = noop


class AdventDay(Day.Base):

    TEST = [
        "[9] [*9] [/2] [1->9] [oct] [bksp]"
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 5)
        self.args_parser.add_argument(
            "--max-presses",
            type=int,
            help="max number of button presses",
            default=1,
            dest="max_presses",
        )
        self.add_args(run_args)



    def run(self):
        from utils import mathutils
        n = 0
        # input is a single line
        m = Microwave(self.input[0])
        unique_vals = self._unique_vals(m)
        debug_print(f"UNIQUE VALS {sorted(list(unique_vals))}")
        n = mathutils.sum(unique_vals)

        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n
 

    def _unique_vals(self, microwave):
        import itertools

        unique_vals = set()
        for i in range(self.max_presses):
            for combos in itertools.product(microwave.buttons.keys(), repeat=i + 1):
                microwave.reset()
                for b in combos:
                    microwave.press(b)
                unique_vals.add(microwave.int_val())
        return unique_vals
