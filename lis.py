import re
from dataclasses import dataclass

EXAMPLE = "4, 1, 13, 7, 0, 2, 8, 11, 3"
MAX_NODES = 120


def parse_input(text):
    if not text.strip():
        raise ValueError("Masukkan minimal satu bilangan.")
    parts = re.split(r"\s*[,;]\s*|\s+", text.strip())
    if len(parts) > 1000:
        raise ValueError("Masukkan maksimal 1.000 bilangan.")

    values = []
    for position, part in enumerate(parts, 1):
        if not re.fullmatch(r"[+-]?[0-9]+", part):
            raise ValueError(f"Periksa posisi {position}. Masukkan bilangan bulat dan pisahkan dengan koma atau spasi.")
        try:
            values.append(int(part))
        except ValueError:
            raise ValueError(f"Angka di posisi {position} terlalu panjang.") from None
    return values


@dataclass
class Result:
    values: list[int]
    lengths: list[int]
    counts: list[int]
    longest: int
    total: int

    def path_at(self, rank):
        if not 0 <= rank < self.total:
            raise IndexError("Jalur di luar rentang.")

        path = []
        for i, value in enumerate(self.values):
            if path and value <= self.values[path[-1]]:
                continue
            if self.lengths[i] != self.longest - len(path):
                continue
            if rank >= self.counts[i]:
                rank -= self.counts[i]
            else:
                path.append(i)
        return path


def solve_lis(values):
    n = len(values)
    lengths = [1] * n
    counts = [1] * n
    for i in reversed(range(n)):
        for j in range(i + 1, n):
            if values[j] <= values[i]:
                continue
            candidate = 1 + lengths[j]
            if candidate > lengths[i]:
                lengths[i] = candidate
                counts[i] = counts[j]
            elif candidate == lengths[i]:
                counts[i] += counts[j]

    longest = max(lengths, default=0)
    total = sum(counts[i] for i in range(n) if lengths[i] == longest)
    return Result(values, lengths, counts, longest, total)


@dataclass
class Node:
    index: int
    parent: int
    depth: int
    column: float


def build_tree(values):
    nodes = []
    next_column = {}

    def visit(index, parent, depth):
        if len(nodes) >= MAX_NODES:
            return None
        node_id = len(nodes)
        node = Node(index, parent, depth, 0)
        nodes.append(node)
        children = []
        for j in range(index + 1, len(values)):
            if index >= 0 and values[j] <= values[index]:
                continue
            child = visit(j, node_id, depth + 1)
            if child is None:
                return None
            children.append(child)

        available = next_column.get(depth, 0)
        if children:
            node.column = (children[0].column + children[-1].column) / 2
            if node.column < available:
                shift = available - node.column
                for descendant in nodes[node_id:]:
                    descendant.column += shift
                    next_column[descendant.depth] = descendant.column + 1
        else:
            node.column = available
        next_column[depth] = node.column + 1
        return node

    if visit(-1, -1, 0) is None:
        return None
    return nodes
