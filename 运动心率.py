#必修一p32
age=float(input("请输入年龄="))          #输入年龄
HRrest=float(input("请输入安静心率="))    #输入安静心率
gender=input("请输入male 或 female:")     #输入性别
if gender=="male":                       #根据输入的性别判
    n = 220
else:
    n = 210
low=(n-age-HRrest)*0.6+HRrest        #计算最适宜运动心率低值
high=(n-age-HRrest)*0.8+HRrest      #计算最适宜运动心率高值
#输出最适宜运动心率的范围
print ("最适宜的运动心率是：",low,"~",high)
