import Day
from utils.debug import debug_print, debug_if

class Microwave:

    @staticmethod
    def append(y):
        return lambda x: y if x == "0" else x + y

    @staticmethod
    def div(y):
        return lambda x: str(int(x) // int(y))

    @staticmethod
    def mult(y):
        return lambda x: str(int(x) * int(y))

    @staticmethod
    def swap(a, b):
        return lambda y: y.replace(a, b)

    @staticmethod
    def to_octal(y):
        return oct(int(y))[2:]

    @staticmethod
    def trim(y):
        return y[:-1] if len(y) > 1 else "0"
        

    
    def __init__(self, button_str):
        self._parse_buttons(button_str)
        self.reset()

    def int_val(self):
        return int(self.val)

    
    def press(self, b):
        #debug_print(f"VAL {self.val} -> {b} -> ", end="")
        op = self.buttons[b]
        self.val = op(self.val)
        #debug_print(self.val)


    def reset(self):
        self.val = "0"


    def _parse_buttons(self, button_str):
        self.buttons = dict()
        for b in button_str.split():
            x = b.replace("[", "").replace("]", "")
            noop = lambda y: y

            if x.isdigit():
                self.buttons[b] = Microwave.append(x)
                continue

            # strip the leading "0o"
            if x == "oct":
                self.buttons[b] = Microwave.to_octal
                continue

            if x == "bksp":
                self.buttons[b] = Microwave.trim
                continue

            if x[0] == "*":
                self.buttons[b] = Microwave.mult(x[1])
                continue
 
            if x[0] == "/":
                self.buttons[b] = Microwave.div(x[1])
                continue

            if "->" in x:
                self.buttons[b] = Microwave.swap(x[0], x[-1])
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
        import itertools
        from utils import mathutils
        n = 0
        # input is a single line
        m = Microwave(self.input[0])
        unique_vals = set()
        for i in range(self.max_presses):
            #for combos in itertools.combinations_with_replacement(m.buttons.keys(), i + 1):
            for combos in itertools.product(m.buttons.keys(), repeat=i + 1):
                m.reset()
                #debug_print(f"COMBO {combos}")
                for b in combos:
                    m.press(b)
                #debug_print(f"FINAL VAL {m.int_val()}")
                unique_vals.add(m.int_val())
        #debug_print(f"UNIQUE VALS {unique_vals}")
        n = mathutils.sum(unique_vals)
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n
 
