import heapq
from collections import defaultdict

class Node:
    def __init__(self, char=None, freq=0, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq

def compute_frequencies(text):
    freq = defaultdict(int)
    for c in text:
        freq[c] += 1
    return freq

def build_huffman_tree(freq_map):
    heap = []
    for char, freq in freq_map.items():
        heapq.heappush(heap, Node(char, freq))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        parent = Node(None, left.freq + right.freq, left, right)
        heapq.heappush(heap, parent)

    return heap[0]

def build_codebook(root):
    codebook = {}

    def traverse(node, path=""):
        if node.char is not None:
            codebook[node.char] = path
            return
        traverse(node.left, path + "0")
        traverse(node.right, path + "1")

    traverse(root)
    return codebook

def huffman_encode(text, codebook):
    return "".join(codebook[c] for c in text)

def huffman_decode(encoded_bits, root):
    result = []
    node = root
    for bit in encoded_bits:
        node = node.left if bit == "0" else node.right
        if node.char is not None:
            result.append(node.char)
            node = root
    return "".join(result)
