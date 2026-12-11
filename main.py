import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    if n == 1:
        ans = 0
    else:
        edges = [(w << 34) | (u << 17) | v for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
        edges.sort()
        p = [-1] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            a = (e >> 17) & 131071
            while p[a] >= 0:
                g = p[a]
                if p[g] >= 0:
                    p[a] = p[g]
                a = g
            b = e & 131071
            while p[b] >= 0:
                g = p[b]
                if p[g] >= 0:
                    p[b] = p[g]
                b = g
            if a != b:
                w = e >> 34
                if p[a] > p[b]:
                    a, b = b, a
                p[a] += p[b]
                p[b] = a
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open(out_dir + "/" + name[:-3] + ".out", "wb") as f:
        f.write(b"%d\n" % ans)


main()
