with open("test") as f:
    grid = [l for l in f.read().splitlines()]

print(grid)
rows = len(grid)
cols = len(grid[0])
plots = dict()

def get_neighbors(r, c, p):
    results = []
    for nr, nc in [(r-1, c), (r, c+1), (r+1, c), (r, c-1)]:
        if nr < 0 or nr >= rows or nc < 0  or nc >= cols or grid[nr][nc] != plant:
            continue
        if grid[nr][nc] == p:
            results.append((nr, nc))
    return results


def is_part_of_plot(r: int, c: int, plot: set):
    p = grid[r][c]
    neighs = get_neighbors(r, c, p)
    if not neighs: return False
    for n in neighs:
        if n in plot: return True
        get_neighbors(n[0], n[1], p)




for r in range(rows):
    for c in range(cols):
        plant = grid[r][c]
        if not plots.get(plant):
            plots[plant] = [{'area': {(r, c)}, 'fence': 0}]
        else:  # new plot with same plant letter
            plots[plant].append({'area': {(r, c)}, 'fence': 0})
        for nr, nc in [(r-1, c), (r, c+1), (r+1, c), (r, c-1)]:
            if nr < 0 or nr >= rows or nc < 0  or nc >= cols or grid[nr][nc] != plant:
                plots[plant][-1]['fence'] += 1

for el in plots.items():
    print(el)


