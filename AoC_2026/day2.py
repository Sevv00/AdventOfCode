class Node:
    def __init__(self, waypoint: str):
        self.waypoint = waypoint
        self.next = None

def init_path():
    start = Node("r")
    orange = Node("o")
    yellow = Node("y")
    green = Node("g")
    blue = Node("b")
    violet = Node("v")
    start.next = orange
    orange.next = yellow
    yellow.next = green
    green.next = blue
    blue.next = violet
    violet.next = start
    return start

def traverse_to_point(path: Node, next_point: str) -> int:
    travel_len = 1
    path = path.next
    while path.waypoint != next_point:
        travel_len += 1
        path = path.next
    return path, travel_len

def task1(filename: str):
    path = init_path()
    path_len = 0
    with open(filename, "r", encoding="utf-8") as data:
        for line in data:
            for char in line:
                path, aux = traverse_to_point(path, char)
                path_len += aux
    print(path_len)

def task2(filename: str):
    path = init_path()
    path_len = 0
    hist = {"r" : 0, "o" : 0, "y" : 0, "g" : 0, "b" : 0, "v" : 0}
    with open(filename, "r", encoding="utf-8") as data:
        for line in data:
            for char in line:
                hist[char] += 1
            longest_path = "r" * hist["r"] + "v" * hist["v"] + "b" * hist["b"] + "g" * hist["g"] + "y" * hist["y"] + "o" * hist["o"]
            for char in longest_path:
                path, aux = traverse_to_point(path, char)
                path_len += aux
    print(path_len)

if __name__ == "__main__":
    task1("input2.txt")
    task2("input2.txt")