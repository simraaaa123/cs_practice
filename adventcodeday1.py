from collections import Counter

file = open('day1advent2026.txt','r')
text = file.readlines()
file.close()

least_three = []
while len(least_three)<3:
    lowest_count = len(text) + 1
    less_common = ''
    for i in text:
        count = 0
        for j in text:
            if i == j:
                count+=1 
        if count<lowest_count and i not in least_three:
            lowest_count = count
            less_common=i
    if less_common != '':
        least_three.append(less_common)
    else:
        break
print(least_three)