import Day
from utils.debug import debug_print, debug_if

class LightGrid:
     
    def __init__(self, grid_str):
        from utils import mathutils

        self.connections = dict()
        self.nodes = set()
        self.center = None

        for line in grid_str:
            d = line.index("-")
            node = line[:d]
            cx = line[d + 1:].split(",")
            self.connections[node] = cx
            self.nodes.add(node)
            self.nodes.update(cx)

        # ensure we have an exhaustive list of connections
        # for every node
        for n in self.nodes:
            # not every node will have an entry; add those here
            if n not in  self.connections:
                self.nodes.add(n)
                self.connections[n] = []
            ncx = self.connections[n]
            for c in [x for x in self.connections.keys() if x != n and x not in ncx and n in self.connections[x]]:
                self.connections[n].append(c)

        # sort connected nodes by the number of connections they have.
        # the idea is to prefer shorter distances in pathing
        for n in self.nodes:
            self.connections[n].sort(key=len)

        #self.grid = Day.Grid.grid_of_size(self.size(), self.size())

        # corners have 2 connections
        self.corners = [x for x in self.nodes if len(self.connections[x]) == 2]

        # interior nodes have 4 connections
        self.interior = [x for x in self.nodes if len(self.connections[x]) == 4]

        # edges have 3 connections
        self.edges = [x for x in self.nodes if len(self.connections[x]) == 3]

        self.center = self.find_center()


    # the center node is interior and equidistant from all corners.
    # the path length is the same as the length of the side of
    # the grid regardless of the actual path found
    def find_center(self):
        c0 = self.corners[0]
        for n in self.interior:
            p0 = self.path(n, c0)
            l0 = len(p0)
            debug_print(f"BASE CORNER PATH LEN {l0}")
            num_ok = 1
            for c in self.corners[1:]:
                p = self.path(n, c)
                if len(p) != l0:
                #if len(p) != self.side_len():
                    break
                num_ok += 1
                debug_print(f"GOOD PATH {p} {num_ok}")
            if num_ok == 4:
                return n
        return None

                    
    def path(self, node1, node2, examined=None, depth=0):
        t = depth * " "
        #debug_print(f"{t}FINDING PATH {node1} -> {node2}")

        # if the node is directly connected, we're done
        if node2 in self.connections[node1]:
            #debug_print(f"{t} {node2} DIRECTLY CONNECTED")
            return [node1, node2]

        # if the two nodes share a connection we're also done
        shared = list(set(self.connections[node1]) & set(self.connections[node2]))
        if shared:
            #debug_print(f"{t}SHARED {shared}")
            return [node1, shared[0], node2]

        p = [node1]
        # prevent loops by examining nodes only once
        e = [node1] if examined is None else examined

        to_check = [x for x in self.connections[node1] if x not in e]
        #debug_print(f"{t}CHECKING {to_check}")
        for c in to_check:
            e.append(c)
            # found the second node in these connections, we're done
            if node2 in c:
                #debug_print(f"{t} FOUND {node2}")
                p.append(node2)
                return p
            #debug_print(f"{t}{node1} NOT IN {to_check}")
            child_path = self.path(c, node2, examined=e, depth=depth+1)
            # since there are no blockages (for part 1 :) the max length
            # of a path (inclusive) between nodes is half the perimeter.
            # try a different child (??)
            if node2 in child_path:
                if len(p) + len(child_path) > 2 * self.side_len() - 1:
                    #debug_print(f"{t}{p + child_path} TOO LONG")
                    continue
                p.extend(child_path)
                break
            #debug_print(f"{t}ADDING {child_path} TO {p}")
            #p.extend(child_path)
            #if node2 in p:
            #    break
        #debug_print(f"{t}FOUND PATH {node1} -> {node2}: {p}")
        return p

    def size(self):
        return len(self.nodes)

    def side_len(self):
        import math
        return int(math.sqrt(self.size()))

class AdventDay(Day.Base):

    #TEST = [
    #    "7-8",
    #    "6-9,8",
    #    "1-4,6",
    #    "5-7,6,2",
    #    "9-2,4",
    #    "3-1",
    #    "8-3",
    #]

    TEST = [
        "a-b,f",
        "b-a,c,g",
        "c-b,d,h",
        "d-c,e,i",
        "e-d,j",
        "f-a,g,k",
        "g-b,f,h,l",
        "h-c,g,i,m",
        "i-d,h,j,n",
        "j-e,i,o",
        "k-f,l,p",
        "l-k,g,m,q",
        "m-h,l,n,r",
        "n-i,m,o,s",
        "o-j,n,t",
        "p-k,q,u",
        "q-p,l,r,v",
        "r-m,q,s,w",
        "s-n,r,t,x",
        "t-o,s,y",
        "u-p,v",
        "v-q,u,w",
        "w-r,v,x",
        "x-s,w,y",
        "y-t,x",
    ]


    def __init__(self, run_args):
        import argparse
        super(AdventDay, self).__init__(2026, 6)
        self.add_args(run_args)


    def run(self):
        n = 0
        self.light_grid = LightGrid(self.input)
        debug_print(f"GRID SIZE {self.light_grid.size()} SIDE {self.light_grid.side_len()}")
        debug_print(f"NUM EDGES {len(self.light_grid.edges)} CORNERS {self.light_grid.corners} NUM INT {len(self.light_grid.interior)}")
        #debug_print(f"C1 - C2 {self.light_grid.path(self.light_grid.corners[0], self.light_grid.corners[1])}")
        #debug_print(f"C1 - C2 {self.light_grid.path('m', 'a')}")
        #debug_print(f"C1 - C2 {self.light_grid.path('m', 'e')}")
        #debug_print(f"C1 - C2 {self.light_grid.path('m', 'u')}")
        #debug_print(f"C1 - C2 {self.light_grid.path('m', 'y')}")
        n = self.light_grid.center
        debug_print(f"RUN {self.year} {self.day}: {n}")
        return n


 
