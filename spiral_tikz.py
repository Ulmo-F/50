x0 = 0
y0 = 0

def spiral(interval: float, min_radius: float, nb_halfcircles: int):
    parity = False
    x = x0
    y = y0
    radius = min_radius + interval * nb_halfcircles / 2
    for i in range(nb_halfcircles):
        if parity:
            print(f"({x},{y}) arc (180:0:{radius})")
            x += 2 * radius
        else:
            print(f"({x},{y}) arc (0:-180:{radius})")
            x -= 2 * radius
        radius -= interval / 2
        parity = not parity


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='create code for a Latex/Tikz spiral')
    parser.add_argument('--interval', '-i',
                        type=float, required=True, action='store',
                        help='radius increase in one turn')
    parser.add_argument('--minradius', '-m',
                        type=float, required=True, action='store',
                        help='radius of the most inner circle')
    parser.add_argument('--number', '-n',
                        type=int, required=True, action='store',
                        help='number of half circles')
    args = parser.parse_args()
    spiral(interval=args.interval, min_radius=args.minradius, nb_halfcircles=args.number)
