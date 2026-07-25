#必修一p53
shu=int(input("请输入十进制数："))
ejz=str("")

if shu <= 0:
    pass
elif shu == 1:
    print(1)
else:
    while shu != 1:
        ys = shu % 2
        ys = str(ys)
        ejz = ys+ejz
        shu = shu // 2
ejz="1"+ejz
print(ejz)