n = int(input("Enter size of array: "))

arr = []

for i in range(n):
    arr.append(input("Enter element: "))

rows = 3
cols = 5

seed = 7

def random_index():
    global seed
    seed = (seed * 17 + 43) % 100
    return seed % n

def create_matrix(start):
    matrix = []
    pos = start

    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(arr[pos])
            pos = pos + 1
            if pos == n:
                pos = 0
        matrix.append(row)

    return matrix

def count_ff(matrix):
    c = 0
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == "FF":
                c = c + 1
    return c

def print_matrix(matrix):
    for i in range(rows):
        for j in range(cols):
            print(matrix[i][j], end=" ")
        print()

start = random_index()
matrix = create_matrix(start)

print("\nInitial Matrix:")
print_matrix(matrix)

while count_ff(matrix) > 4:

    old = [[0 for j in range(cols)] for i in range(rows)]

    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == "FF":
                old[i][j] = 1

    start = random_index()
    new_matrix = create_matrix(start)

    new_ff = False
    all_ff = True

    for i in range(rows):
        for j in range(cols):

            if new_matrix[i][j] != "FF":
                all_ff = False

            if new_matrix[i][j] == "FF" and old[i][j] == 0:
                new_ff = True

            if old[i][j] == 1:
                new_matrix[i][j] = "FF"

    matrix = new_matrix

    print("\nNew Matrix:")
    print_matrix(matrix)

    if new_ff == False or all_ff == True:
        break

print("\nFinal Matrix:")
print_matrix(matrix)
print("Total FF =", count_ff(matrix))