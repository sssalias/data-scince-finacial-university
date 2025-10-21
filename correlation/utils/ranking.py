def rank_values(values):
    n = len(values)
    indexed = list(enumerate(values))
    sorted_indexed = sorted(indexed, key=lambda x: x[1])
    
    ranks = [0] * n
    i = 0
    while i < n:
        val = sorted_indexed[i][1]
        same = [sorted_indexed[i]]
        j = i + 1
        while j < n and sorted_indexed[j][1] == val:
            same.append(sorted_indexed[j])
            j += 1
        
        avg_rank = (i + 1 + j) / 2
        for idx, _ in same:
            ranks[idx] = avg_rank
        i = j
    return ranks
