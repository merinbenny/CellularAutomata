#Author-Merin Benny
'''b). Modify the CA of problem 6a to use the von Neumann neighborhood

including the cell itself and assess whether self-replication works.'''

def automata_2d(p):

    grid_size = 20
    steps = 10

    initial = [[0] * grid_size for _ in range(grid_size)]

    initial[0][0] = 1
    initial[0][1] = 1
    initial[1][0] = 1
    initial[1][1] = 1

    memory = []
    memory.append([row.copy() for row in initial])

    current = [row.copy() for row in initial]

    for _ in range(steps):

        old_matrix = [row.copy() for row in current]
        new_matrix = []

        for i in range(len(initial)):
            new_matrix.append([0] * grid_size)

        for i in range(len(initial)):
            for j in range(len(initial[i])):

                self_cell = old_matrix[i][j]

                left = old_matrix[i][j-1] if j > 0 else 0
                right = old_matrix[i][j+1] if j < len(old_matrix[i]) - 1 else 0
                above = old_matrix[i-1][j] if i > 0 else 0
                below = old_matrix[i+1][j] if i < len(old_matrix) - 1 else 0

                new_matrix[i][j] = (self_cell + left + right + above + below) % p

        for row in new_matrix:
            print(row)

        current = new_matrix
        memory.append([row.copy() for row in new_matrix])

    return memory

def export_2d(storage, filename):

    height_grid = len(storage)
    width_grid = len(storage[0])

    with open(filename, "w") as f:

        f.write(f"x={width_grid},y={height_grid}\n")

        for y in range(height_grid):
            x = 0
            run_length = 0
            prev = storage[y][0]

            for x in range(width_grid):

                cell = storage[y][x]

                if cell == prev:
                    run_length += 1
                else:
                    symbol = "b" if prev == 0 else "o"
                    f.write(f"{run_length}{symbol}")
                    run_length = 1
                    prev = cell

            symbol = "b" if prev == 0 else "o"
            f.write(f"{run_length}{symbol}")
            f.write("$\n")

        f.write("!\n")


prime_input = [2, 5, 11]

for p in prime_input:
    print("Prime =", p)

    storage = automata_2d(p)
    export_2d(storage, f"ca_prime_{p}6b.rle")

