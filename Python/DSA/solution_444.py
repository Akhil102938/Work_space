from collections import defaultdict, deque
from typing import List


class Solution:
    def sequenceReconstruction(self, org: List[int], seqs: List[List[int]]) -> bool:
        """
        Check whether the original sequence `org` can be uniquely reconstructed
        from the sequences in `seqs`.

        Strategy:
        1. Build a directed graph where each edge u -> v means u must come
           immediately before v in the reconstruction.
        2. Use Kahn's algorithm for topological sort.
        3. The reconstruction is unique only if, at every step, exactly one
           node has in-degree 0 (no ambiguity in choosing the next element).
        4. The resulting topological order must equal `org`.
        """
        # Collect all nodes appearing in seqs
        nodes = set()
        for seq in seqs:
            for num in seq:
                nodes.add(num)

        # The set of numbers in seqs must exactly match the set in org
        if nodes != set(org):
            return False

        # Build graph and in-degree map
        graph = defaultdict(set)
        indegree = {node: 0 for node in nodes}

        for seq in seqs:
            for i in range(len(seq) - 1):
                u, v = seq[i], seq[i + 1]
                # Avoid counting duplicate edges
                if v not in graph[u]:
                    graph[u].add(v)
                    indegree[v] += 1

        # Kahn's algorithm
        queue = deque([node for node in nodes if indegree[node] == 0])
        result = []

        while queue:
            # More than one node with in-degree 0 => multiple valid orders
            if len(queue) > 1:
                return False

            node = queue.popleft()
            result.append(node)

            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Must have processed all nodes and the order must match org
        return result == org


# -------------------- Example usage / tests --------------------
if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        # (org, seqs, expected)
        ([1, 2, 3], [[1, 2], [1, 3]], False),  # ambiguous: [1,2,3] or [1,3,2]
        ([1, 2, 3], [[1, 2]], False),          # missing info about 3
        ([1, 2, 3], [[1, 2], [1, 3], [2, 3]], True),  # unique: [1,2,3]
        ([4, 1, 5, 2, 6, 3], [[5, 2, 6, 3], [4, 1, 5, 2]], True),
        ([1], [[1]], True),
        ([1], [[], []], False),               # seqs empty -> no info
        ([1, 2], [[1, 2], [1, 2]], True),
        ([1, 2, 3], [[1, 2], [1, 3], [2, 3], [3, 2]], False),  # cycle -> invalid
    ]

    for org, seqs, expected in test_cases:
        actual = sol.sequenceReconstruction(org, seqs)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status}: org={org}, seqs={seqs}, expected={expected}, got={actual}")