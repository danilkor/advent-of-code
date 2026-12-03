lines = list()
file = open("input.txt", "r")
for each in file:
    lines.append(each)

squares = 0

grid: list[list] = list()

for row_i in range(len(lines)):
    line = lines[row_i]
    row_list = list()
    for ch in line:
        if ch != "\n":
            row_list.append(ch)
    grid.append(row_list)

debug = False

for cur_row in range(len(grid) - 1):
    for cur_col in range(len(grid[cur_row]) - 1):
        if grid[cur_row][cur_col] == '#':
            for offset_row in range(len(grid) - cur_row):
                for offset_col in range(1, len(grid[cur_row]) - cur_col):
                    # 1..2 .1..
                    # .... ...2
                    # .... 3...
                    # 3..4 ..4.
                    row_2 = cur_row + offset_row
                    col_2 = cur_col + offset_col
                    if grid[row_2][col_2] == '#':
                        row_3 = cur_row + offset_col
                        col_3 = cur_col - offset_row
                        if 0 <= row_3 < len(grid) and 0 <= col_3 < len(grid[cur_row]):
                            if grid[row_3][col_3] == '#':
                                row_4 = row_2 + offset_col
                                col_4 = col_2 - offset_row
                                if 0 <= row_4 < len(grid) and 0 <= col_4 < len(grid[cur_row]):
                                    if grid[row_4][col_4] == '#':
                                        squares += 1

                                        if debug:
                                            test = list()
                                            for each in grid:
                                                test.append(each.copy())
                                            test[cur_row][cur_col] = '1'
                                            test[row_2][col_2] = '2'
                                            test[row_3][col_3] = '3'
                                            test[row_4][col_4] = '4'
                                            for each in test:
                                                print(each)

            # Original Solution for Part I
            # for size in range(1, (min(len(grid), len(grid[cur_row]) - max(cur_row, cur_col)))):
            #    if grid[cur_row][cur_col+size] == '#' and grid[cur_row+size][cur_col] == '#' and grid[cur_row+size][cur_col+size] == '#':
            #         squares += 1

print('Squares: ' + str(squares))