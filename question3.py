n = int(input("Enter size of array: "))

arr = []

for i in range(n):
    arr.append(int(input("Enter element: ")))

seed = 7
sum = 0
count = 0

while count < 4:
    seed = (seed * 17 + 43) % 100
    index = seed % n

    print("Selected:", arr[index])

    if arr[index] == 0:
        break

    sum = sum + arr[index]
    count = count + 1

print("Sum =", sum)

if count > 0:
    avg = sum / count
    print("Average = %.2f" % avg)
else:
    print("Average = 0.00")