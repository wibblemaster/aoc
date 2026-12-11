def main():
    # waypoints = "obbvb"
    t = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv" * 1000
    with open("wibble.txt") as f:
       waypoints = f.read()
    
    waypoints = waypoints.strip()

    print(t)
    next_start = 1

    locn = t.find(waypoints[0], next_start)
    print(waypoints[0],locn)

    for i in waypoints[1:]:
        next_start = locn + 1
        locn = t.find(i, next_start)
        print(i, locn)

    print(locn)

if __name__ == "__main__":
    main()
