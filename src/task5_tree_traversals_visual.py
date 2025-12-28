import uuid
from collections import deque
from typing import List, Optional

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root: Node, title: str = "Tree", pause: float = 0.7):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.clf()
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.pause(pause)


def collect_nodes_bfs(root: Node) -> List[Node]:
    """Collect nodes in BFS order (for stable color scaling)."""
    q = deque([root])
    res: List[Node] = []
    seen = set()
    while q:
        node = q.popleft()
        if node.id in seen:
            continue
        seen.add(node.id)
        res.append(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return res


def gradient_colors(n: int) -> List[str]:
    """
    Generate n hex colors from dark to light.
    Using grayscale for simplicity: #1E1E1E -> #E0E0E0
    """
    if n <= 1:
        return ["#808080"]
    start = 30
    end = 224
    colors = []
    for i in range(n):
        v = int(start + (end - start) * (i / (n - 1)))
        colors.append(f"#{v:02X}{v:02X}{v:02X}")
    return colors


def dfs_visual(root: Node) -> List[int]:
    """
    DFS using stack (no recursion). Visit order: root, left, right.
    Colors assigned step-by-step (dark -> light).
    """
    order_nodes: List[Node] = []
    stack = [root]
    seen = set()

    while stack:
        node = stack.pop()
        if node.id in seen:
            continue
        seen.add(node.id)
        order_nodes.append(node)

        # push right then left so left is processed first
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    colors = gradient_colors(len(order_nodes))
    for step, (node, col) in enumerate(zip(order_nodes, colors), start=1):
        node.color = col
    return [n.val for n in order_nodes]


def bfs_visual(root: Node) -> List[int]:
    """
    BFS using queue (no recursion). Colors assigned step-by-step (dark -> light).
    """
    order_nodes: List[Node] = []
    q = deque([root])
    seen = set()

    while q:
        node = q.popleft()
        if node.id in seen:
            continue
        seen.add(node.id)
        order_nodes.append(node)

        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

    colors = gradient_colors(len(order_nodes))
    for node, col in zip(order_nodes, colors):
        node.color = col
    return [n.val for n in order_nodes]


def run_step_visualization(root: Node, traversal: str, pause: float = 0.8) -> None:
    """
    Step-by-step visualization: we recolor nodes one-by-one and redraw.
    traversal: "DFS" or "BFS"
    """
    # reset all to base color
    for node in collect_nodes_bfs(root):
        node.color = "skyblue"

    # compute visiting order using required stack/queue logic
    if traversal == "DFS":
        order_vals: List[int] = []
        order_nodes: List[Node] = []
        stack = [root]
        seen = set()
        while stack:
            node = stack.pop()
            if node.id in seen:
                continue
            seen.add(node.id)
            order_nodes.append(node)
            order_vals.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    else:
        order_vals = []
        order_nodes = []
        q = deque([root])
        seen = set()
        while q:
            node = q.popleft()
            if node.id in seen:
                continue
            seen.add(node.id)
            order_nodes.append(node)
            order_vals.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

    colors = gradient_colors(len(order_nodes))

    plt.figure(figsize=(9, 6))
    for i, (node, col) in enumerate(zip(order_nodes, colors), start=1):
        node.color = col
        draw_tree(root, title=f"{traversal} step {i}: visit {node.val}", pause=pause)

    print(f"{traversal} order:", order_vals)
    plt.show()


def build_sample_tree() -> Node:
    r"""
    Same sample as in the task statement:
        0
       / \
      4   1
     / \  /
    5  10 3
    """
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


def main() -> None:
    print("=== Task 5: DFS & BFS Traversal Visualization (no recursion) ===")
    root = build_sample_tree()

    run_step_visualization(root, "DFS", pause=0.8)
    run_step_visualization(root, "BFS", pause=0.8)


if __name__ == "__main__":
    main()