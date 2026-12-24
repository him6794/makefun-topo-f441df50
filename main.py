import os, heapq

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = None
    for fn in os.listdir(in_dir):
        if fn.endswith('.in'):
            name = fn
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    idx = 0
    g = nums[idx]; idx += 1
    out_lines = []
    push = heapq.heappush; pop = heapq.heappop; heapify = heapq.heapify
    for _ in range(g):
        n = nums[idx]; m = nums[idx+1]; idx += 2
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        for _ in range(m):
            u = nums[idx]; v = nums[idx+1]; idx += 2
            adj[u].append(v)
            indeg[v] += 1
        heap = [v for v in range(n) if indeg[v] == 0]
        heapify(heap)
        order = []
        app = order.append
        while heap:
            u = pop(heap)
            app(str(u))
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    push(heap, v)
        out_lines.append(' '.join(order))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(out_lines) + '\n')

if __name__ == '__main__':
    main()
