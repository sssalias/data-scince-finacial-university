from scipy.stats import rankdata
from itertools import combinations

from utils.ranking import rank_values
from utils.solve_spearman_correlation import solve_spearman_correlation


def sparman_exmaple():
    value = {
        'Эксперт 1': [5, 1, 0, 1, 1, 4, 6, 6, 5, 7, 6, 3, 1, 10, 3, 5],
        'Эксперт 2': [6, 1, 9, 10, 3, 2, 1, 5, 9, 4, 8, 3, 3, 6, 7],
        'Эксперт 3': [2, 5, 4, 5, 8, 3, 9, 10, 4, 1, 6, 5, 6, 2, 8]
    }

    ranks_by_scipy = {name: rankdata(scores) for name, scores in value.items()}

    ranks_by_me = {name: rank_values(scores) for name, scores in value.items()}


    results = []


    for (name_first, rank_first), (name_second, rank_second) in combinations(ranks_by_scipy.items(), 2):
        p = solve_spearman_correlation(rank_first, rank_second)
        results.append(((name_first, name_second), p))


    agreed_pair, agreed_p = max(results, key=lambda x: abs(x[1]))
    print(f'СПИРМЕН: Значения: {results}. Самая согласованная пара: {agreed_pair}, p={agreed_p}')