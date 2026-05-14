poetry = '远看泰山黑乎乎，上头细来下头粗，茹把泰山倒过来，下头细来上头粗.茹'
#将所有的'茹'换成'如'
right_poetry = poetry.replace('茹','如')
print(right_poetry)
#只替换第一个'茹'
right_poetry = poetry.replace('茹','如',1)
print(right_poetry)
