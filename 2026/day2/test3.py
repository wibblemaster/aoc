from collections import Counter

def main():
    # waypoints = "rybryb"
    new_prog = ""
    t = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv" * 1000
    with open("wibble.txt") as f:
        waypoints = f.read()
   
    waypoints = waypoints.strip()

    print(waypoints)
    c = Counter(waypoints)
    print(c)
    next_start = 1

    while c:
        dist = []
        for i in sorted(c):
            dist.append((i, t.find(i, next_start)))

        if any(position == -1 for _, position in dist):
            raise ValueError("Not all waypoints can be found after the current position")

        dist.sort(key = lambda x: x[1], reverse = True)
        print(dist[0])

        waypoint, locn = dist[0]
        c[waypoint] -= 1
        if c[waypoint] == 0:
            del c[waypoint]
        new_prog += waypoint
        next_start = locn + 1

    print(new_prog)
    print(locn)

if __name__ == "__main__":
    main()
