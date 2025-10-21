from utils.ranking import rank_values
from utils.solve_kendal_correlation import solve_kendal_correlation


def kendal_example():
    value = {
        'expert_first': [75, 61, 67, 55, 86, 79, 58, 97, 96, 65, 63, 86, 98, 71, 58, 61, 61, 61, 73, 91],
        'expert_second': [87, 55, 80, 80, 76, 90, 51, 57, 87, 69, 80, 54, 100, 61, 79, 52, 61, 66, 86, 68]
    }

    ranks = {name: rank_values(scores) for name, scores in value.items()}

    t = solve_kendal_correlation(ranks.get('expert_first'), ranks.get('expert_second'))

    print(t)