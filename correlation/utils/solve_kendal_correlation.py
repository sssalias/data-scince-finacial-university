def solve_kendal_correlation(x: list[float | int], y: list[float | int]):

    count = len(x)
    cc = 0
    dc = 0

    for i in range(count):
        for j in range(i + 1, count):
            dx = x[i] - x[j]
            dy = y[i] - y[j]

            if dx == 0 or dy == 0:
                continue
            elif dx * dy > 0:
                cc += 1
            elif dx * dy < 0:
                dc += 1

    count_pairs = cc + dc

    t = (cc - dc)/count_pairs

    return  t