import unittest
from itertools import combinations, product

from lis import EXAMPLE, build_tree, parse_input, solve_lis


class TestLIS(unittest.TestCase):
    def test_example(self):
        values = parse_input(EXAMPLE)
        result = solve_lis(values)
        self.assertEqual((result.longest, result.total), (4, 4))
        self.assertEqual([result.path_at(k) for k in range(4)], [
            [0, 3, 6, 7], [1, 3, 6, 7], [1, 5, 6, 7], [4, 5, 6, 7]
        ])
        with self.assertRaises(IndexError):
            result.path_at(4)

    def test_input(self):
        self.assertEqual(parse_input(" -05, +3; 0  5 "), [-5, 3, 0, 5])
        self.assertEqual(parse_input("9007199254740992"), [9007199254740992])
        for text in ["", "1,,3", "4,", "2.5", "1 x", "1 " * 1001]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_input(text)

    def test_tree_layout(self):
        for values in [parse_input(EXAMPLE), [3, 1, 4, 1, 5, 9], list(range(6))]:
            nodes = build_tree(values)
            last = {}
            for i, node in enumerate(nodes):
                self.assertGreaterEqual(node.column, last.get(node.depth, -1) + 1)
                last[node.depth] = node.column
                children = [n.column for n in nodes if n.parent == i]
                if children:
                    self.assertEqual(node.column, (children[0] + children[-1]) / 2)

    def test_short_sequences(self):
        for n in range(1, 8):
            for values in product([-1, 0, 1], repeat=n):
                for size in range(n, 0, -1):
                    paths = [list(p) for p in combinations(range(n), size)
                             if all(values[a] < values[b] for a, b in zip(p, p[1:]))]
                    if paths:
                        break
                result = solve_lis(values)
                self.assertEqual((result.longest, result.total), (size, len(paths)))
                self.assertEqual([result.path_at(i) for i in range(result.total)], paths)
                nodes = build_tree(values)
                deepest = []
                for node in nodes:
                    if node.depth == size:
                        path = []
                        while node.depth:
                            path.append(node.index)
                            node = nodes[node.parent]
                        deepest.append(path[::-1])
                self.assertEqual(deepest, paths)

    def test_large_tree(self):
        values = [i >> 1 for i in range(1000)]
        self.assertIsNone(build_tree(values))
        result = solve_lis(values)
        self.assertEqual(result.longest, 500)
        self.assertEqual(result.total, 2**500)
        self.assertEqual(result.path_at(result.total - 1), list(range(1, 1000, 2)))


if __name__ == "__main__":
    unittest.main()
