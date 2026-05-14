# 方法1：使用两个for循环实现
print("九九乘法表：")
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}×{i}={i*j}", end="\t")
    print()

print("\n" + "="*50 + "\n")

# 方法2：使用列表推导式实现
print("九九乘法表（列表推导式实现）：")
result = ["\t".join([f"{j}×{i}={i*j}" for j in range(1, i+1)]) for i in range(1, 10)]
print("\n".join(result))

print("\n" + "="*50 + "\n")

# 方法3：格式化输出为表格形式
print("九九乘法表（表格形式）：")
print("   ", end="")
for i in range(1, 10):
    print(f"{i:8}", end="")
print("\n   " + "-"*72)

for i in range(1, 10):
    print(f"{i} |", end="")
    for j in range(1, 10):
        if j <= i:
            print(f"{j}×{i}={i*j:2}", end=" ")
        else:
            print(" " * 8, end="")
    print()
