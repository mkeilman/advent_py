import Day
from utils.debug import debug_print, debug_if

class AdventDay(Day.Base):

    TEST = [
        "57",
        "57",
        "55",
        "57",
        "76",
        "78",
        "57",
        "45",
        "43",
        "78",
        "43",
        "76",
        "43",
        "78",
        "57",
        "45",
        "57",
        "76",
        "43",
        "43",
        "76",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 1)
        self.args_parser.add_argument(
            "--num-ids",
            type=int,
            help="number of ids to multiply",
            default=3,
            dest="num_ids",
        )
        self.args_parser.add_argument(
            "--most-least",
            type=str,
            help="",
            choices=["most", "least"],
            default="most",
            dest="most_least",
        )
        self.add_args(run_args)


    def run(self):
        from utils import mathutils
        n = 0
        self.id_codes = sorted(self._parse())
        self.id_counts = self._id_counts()
        n = mathutils.product([x[0] for x in self._ids_extremum()])
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


    def _ids_extremum(self):
        from operator import itemgetter
        return sorted(self.id_counts.items(), key=itemgetter(1), reverse=self.most_least == "most")[0:self.num_ids]
    

    def _id_counts(self):
        counts = dict()
        for i in set(self.id_codes):
            counts[i] = self.id_codes.count(i)
        return counts


    def _parse(self):
        return [int(x) for x in self.input]


    
