#序列型
listA = listB = [1,2,3,4,5]
listC = [1,2,3,4,5]
listD = listC
listE = [1,2,3]

print(listA is listB)
print(listA == listB)
print(listC == listB)
print(listC is listB)
print(listE == listA)
print(listE is listA)
