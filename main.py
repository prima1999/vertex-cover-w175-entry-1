import os


def greedy_bound(adj, cand):
    bound = 0
    while cand:
        pick = -1
        pick_deg = 41
        rest = cand
        while rest:
            bit = rest & -rest
            v = bit.bit_length() - 1
            rest ^= bit
            deg = (adj[v] & cand).bit_count()
            if deg < pick_deg:
                pick_deg = deg
                pick = v
        bound += 1
        cand &= ~((1 << pick) | adj[pick])
    return bound


def sparse_alpha(adj, cand):
    best = greedy_bound(adj, cand)

    def search(adj, cand, cur):
        nonlocal best
        while cand:
            if cur + cand.bit_count() <= best:
                return
            branch = -1
            branch_deg = -1
            low = -1
            fold = -1
            rest = cand
            while rest:
                bit = rest & -rest
                v = bit.bit_length() - 1
                rest ^= bit
                deg = (adj[v] & cand).bit_count()
                if deg <= 1:
                    low = v
                    break
                if deg == 2 and fold < 0:
                    fold = v
                if deg > branch_deg:
                    branch_deg = deg
                    branch = v
            if low >= 0:
                cur += 1
                cand &= ~((1 << low) | adj[low])
                continue
            if fold >= 0:
                nb = adj[fold] & cand
                a_bit = nb & -nb
                a = a_bit.bit_length() - 1
                b = (nb ^ a_bit).bit_length() - 1
                if not (adj[a] >> b) & 1:
                    merged = (adj[a] | adj[b]) & cand
                    merged &= ~((1 << fold) | (1 << a) | (1 << b))
                    new_adj = adj[:]
                    new_adj[fold] = merged
                    rest = merged
                    while rest:
                        bit = rest & -rest
                        u = bit.bit_length() - 1
                        rest ^= bit
                        new_adj[u] = (adj[u] & ~((1 << a) | (1 << b))) | (1 << fold)
                    search(new_adj, cand & ~((1 << a) | (1 << b)), cur + 1)
                    return
            if branch < 0:
                branch = fold
            search(adj, cand & ~((1 << branch) | adj[branch]), cur + 1)
            cand &= ~(1 << branch)
        if cur > best:
            best = cur

    search(adj, cand, 0)
    return best


def dense_alpha(adj, cand, n):
    full = (1 << n) - 1
    cadj = [full & ~adj[v] & ~(1 << v) for v in range(n)]
    best = greedy_bound(adj, cand)

    def expand(depth, pool):
        nonlocal best
        order = []
        bounds = []
        uncolored = pool
        color = 0
        while uncolored:
            color += 1
            avail = uncolored
            while avail:
                bit = avail & -avail
                v = bit.bit_length() - 1
                order.append(v)
                bounds.append(color)
                uncolored ^= bit
                avail &= ~cadj[v]
                avail &= ~bit
        for i in range(len(order) - 1, -1, -1):
            if depth + bounds[i] <= best:
                return
            v = order[i]
            new_pool = pool & cadj[v]
            if new_pool:
                expand(depth + 1, new_pool)
            elif depth + 1 > best:
                best = depth + 1
            pool &= ~(1 << v)

    expand(0, cand)
    return best


def cover_size(adj, n):
    if n == 0:
        return 0
    degree_sum = 0
    for v in range(n):
        degree_sum += adj[v].bit_count()
    if degree_sum == 0:
        return 0
    if 5 * n <= 2 * degree_sum <= 16 * n:
        order = sorted(range(n), key=lambda v: adj[v].bit_count())
        pos = [0] * n
        for i, v in enumerate(order):
            pos[v] = i
        renamed = [0] * n
        for i, v in enumerate(order):
            mask = 0
            rest = adj[v]
            while rest:
                bit = rest & -rest
                u = bit.bit_length() - 1
                rest ^= bit
                mask |= 1 << pos[u]
            renamed[i] = mask
        adj = renamed
    alpha = 0
    seen = 0
    for start in range(n):
        if (seen >> start) & 1:
            continue
        comp = 1 << start
        frontier = comp
        seen |= comp
        while frontier:
            reached = 0
            rest = frontier
            while rest:
                bit = rest & -rest
                v = bit.bit_length() - 1
                rest ^= bit
                reached |= adj[v]
            frontier = reached & ~seen
            seen |= frontier
            comp |= frontier
        size = comp.bit_count()
        if size == 1:
            alpha += 1
            continue
        comp_degrees = 0
        rest = comp
        while rest:
            bit = rest & -rest
            v = bit.bit_length() - 1
            rest ^= bit
            comp_degrees += (adj[v] & comp).bit_count()
        if 2 * comp_degrees < 7 * size:
            alpha += sparse_alpha(adj, comp)
        else:
            alpha += dense_alpha(adj, comp, n)
    return n - alpha


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as handle:
            numbers = list(map(int, handle.read().split()))
        answers = []
        total = numbers[0] if numbers else 0
        idx = 1
        for _ in range(total):
            n = numbers[idx]
            m = numbers[idx + 1]
            idx += 2
            adj = [0] * n
            for _ in range(m):
                u = numbers[idx]
                v = numbers[idx + 1]
                idx += 2
                adj[u] |= 1 << v
                adj[v] |= 1 << u
            answers.append(str(cover_size(adj, n)))
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as handle:
            handle.write("\n".join(answers))
            if answers:
                handle.write("\n")


if __name__ == "__main__":
    main()
