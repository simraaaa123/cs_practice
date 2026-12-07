dial = 50
count = 0
file = open('d1adventcode.txt','r')
text=file.readlines()
file.close()

for line in text:
    direction = line[0]
    number = int(line[1:])

    if direction == 'L':
            dial = (dial - number)%100
            if dial == 0:
                count += 1

    if direction =='R':
        dial = (dial + number)%100
        if dial == 0:
            count+=1
    
print (count)
