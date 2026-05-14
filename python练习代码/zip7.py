#迭代器一次性：这里都使用了list查看
data = zip([1,2], [3,4])
print("第一次查看data:", list(data))
print("第二次查看data", list(data))

seasons = ['春', '夏']
enum = enumerate(seasons)
print("第一次查看enum:", list(enum))
print("第二次查看enum:", list(enum))

nums1 = [1, 2, 3]
nums2 = [4, 5, 6]
squares = map(pow, nums1, nums2)
print("第一次查看squares:", list(squares))
print("第二次查看squares:", list(squares))
