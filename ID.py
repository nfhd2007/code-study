target=0                  #设置初始值
f1=open('copy.txt', 'r')  #打开备份文件
list1=f1.readlines()      #按行读取备份文件
for line in list1:        #依次处理列表list1中的数据
    target= target+int(line)  #将读取的数据做加运算
f1.close()                #关闭备份文件

f2=open('trouble.txt', 'r') #打开故障文件
list2=f2.readlines()        #按行读取故障文件
for line in list2:          #依次处理列表list2中的数据
    target= target - int(line) #将读取的数据做减运算
f2.close()                  #关闭故障文件
print("被误删的ID号是:", target) #输出被误删的ID号