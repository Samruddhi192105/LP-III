import heapq
from collections import Counter


class Node:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def build_codes(node, code="", result=None):
    if result is None:
        result = {}
    if node.char is not None:
        result[node.char] = code or "0"
    else:
        build_codes(node.left, code + "0", result)
        build_codes(node.right, code + "1", result)
    return result


text = input("Enter text: ")
if not text:
    print("Text cannot be empty.")
else:
    heap = [Node(ch, count) for ch, count in Counter(text).items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        heapq.heappush(heap, Node(None, left.freq + right.freq, left, right))

    codes = build_codes(heap[0])
    encoded = "".join(codes[ch] for ch in text)
    print("Huffman codes:", codes)
    print("Encoded text:", encoded)
