n = int(input("Enter size of array: "))

arr = []

for i in range(n):
    arr.append(int(input("Enter element: ")))

seed = 5

seed = (seed * 17 + 43) % 100
index = seed % n

print("Random Index:", index)
print("Next 3 Elements:")

for i in range(3):
    print(arr[(index + i) % n])