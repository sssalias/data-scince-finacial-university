from math import pow

def solve_spearman_correlation(ranks_first: list[float | int],
                        ranks_second: list[float | int]) -> float:
    # находим количество элментов всех списков, чтобы сравнить их
    count_first, count_second = len(ranks_first), len(ranks_second)

    if count_first != count_second:
        raise IndexError('Количество элментов в списках должно быть одинаковым!')
    
    count = count_first

    # находим сумму квадратов разности (d^2) между рангами
    d_squared_sum = sum(pow((r1 - r2), 2) for r1, r2 in zip(ranks_first, ranks_second))
    
    # находим коэффицент p

    p = 1 - (6 * d_squared_sum) / (count * (pow(count, 2) - 1))

    return p