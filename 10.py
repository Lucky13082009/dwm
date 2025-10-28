# Simple PageRank in Python

links = {
    'A': ['B', 'C'],
    'B': ['C'],
    'C': ['A'],
    'D': ['C']
}

d = 0.85
ranks = {page: 1/len(links) for page in links}

for _ in range(20):
    new_ranks = {}
    for page in links:
        new_ranks[page] = (1 - d) / len(links)
        for other, outlinks in links.items():
            if page in outlinks:
                new_ranks[page] += d * ranks[other] / len(outlinks)
    ranks = new_ranks

print(ranks)
