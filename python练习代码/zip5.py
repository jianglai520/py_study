x = (1, 3, 10)
y = (5, 2, 2)
output = []

for a, b in zip(x, y):
    output.append(pow(a, b))

print(output)
