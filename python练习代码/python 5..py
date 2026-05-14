name = input('请输入您的姓名：')
print('hello,',name)

age = int(input('请输入您的年龄：'))

if age >= 60:
  print('您当前是老年人啦，要保重身体健康哦～')
elif 60 > age >= 30:
    print('你好，中年人！革命尚未完成,继续加油！')
elif 30 >age >=18:
  print('加油年轻人，美好的未来等你创造！')
else:
  print('你还是未成年，好好读书哦～')
