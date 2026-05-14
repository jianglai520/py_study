s = 'pyhton'
iter_s = iter(s)

while True:
    try:
        e = next(iter_s)
        print(e)
    except StopIteration:
        print("取完了")
        break
