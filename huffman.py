import heapq
from collections import defaultdict


def compute_frequencies(text):
    freq = defaultdict(int)
    for c in text:
        freq[c] += 1
    return freq

