def main():
    waypoints = "rybryb"
    new_prog = ""
    # t = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv" * 1000
    with open("wibble-demo.txt") as f:
       t = f.read()
   
    t = t.strip() 

    print(t)
    next_start = 1

    dist = []
    for i in set(waypoints):
        dist.append((i, t.find(i, next_start)))

    dist.sort(key = lambda x: x[1], reverse = True)
    print(dist[0])

    waypoints = waypoints.replace(dist[0][0], '', count=1)
    new_prog += dist[0][0]
    
    locn = t.find(dist[0][0], next_start)

    dist = []
    for i in set(waypoints[1:]):
        next_start = locn + 1

        locn = t.find(i, next_start)
        print(i, locn)

    print(locn)

if __name__ == "__main__":
    main()
