import numpy

number = [3, 5, 2, 3, 8, 5, 3, 2, 7, 5, 5]
numbers = numpy.array(number)
dic = {}
for i in range(len(numbers)):
    x = numbers[i]
    print(x)
    if x in dic:
        dic[x] = dic[x]+1
        print("count number:",i,":",dic[x])
    else:
        dic[x] = 1
        print("first number:",i,":",dic[x])
for j in dic:
    print(j,":",dic[j])

max_value = max(dic.values())
for z in dic:
    if dic[z] == max_value:
        print("Most frequent number: ",z)
        print("Count: ",dic[z])

%runfile C:/Users/user/Downloads/untitled2.py --wdir
3
first number: 0 : 1
5
first number: 1 : 1
2
first number: 2 : 1
3
count number: 3 : 2
8
first number: 4 : 1
5
count number: 5 : 2
3
count number: 6 : 3
2
count number: 7 : 2
7
first number: 8 : 1
5
count number: 9 : 3
5
count number: 10 : 4
3 : 3
5 : 4
2 : 2
8 : 1
7 : 1
Most frequent number:  5
Count:  4
