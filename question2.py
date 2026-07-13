n = int(input("Enter size of array: "))

arr = []

for i in range(n):
    arr.append(input("Enter element: "))

seed = 7

for i in range(n):
    seed = (seed * 17 + 43) % 100
    j = seed % n

    temp = arr[i]
    arr[i] = arr[j]
    arr[j] = temp

k = 0

print("4 x 4 Matrix:")
for i in range(4):
    for j in range(4):
        print(arr[k % n], end=" ")
        k = k + 1
    print()

print("Duplicate Elements:")

visited = []

for i in range(16):
    element = arr[i % n]

    found = False
    for x in visited:
        if x == element:
            found = True
            break

    if found:
        continue

    count = 0
    for j in range(16):
        if arr[j % n] == element:
            count = count + 1

    if count > 1:
        print(element, ":", count)

    visited.append(element)