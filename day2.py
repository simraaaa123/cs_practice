file = open ('d2adventcode.txt','r')
text = file.read()
file.close()

colours = 'roygbv'
position = 0
total = 0 
best_letter = ''

while len(text)>0:
    biggest_distance = -1
    for letter in text:
        new_position = 0
        if letter == 'r':
            new_position = 0
        elif letter == 'o':
            new_position = 1
        elif letter == 'y':
            new_position = 2
        elif letter == 'g':
            new_position = 3
        elif letter == 'b':
            new_position = 4
        elif letter == 'v':
            new_position = 5
        distance = new_position - position

        if distance <=0:
            distance = distance+6
        if distance>biggest_distance:
            biggest_distance = distance
            best_letter = letter
    total = total + biggest_distance

    if best_letter == 'r':
        new_position = 0
    elif best_letter == 'o':
        new_position = 1
    elif best_letter == 'y':
        new_position = 2
    elif best_letter == 'g':
        new_position = 3
    elif best_letter == 'b':
        new_position = 4
    elif best_letter == 'v':
        new_position = 5
    position = new_position
    text = text.replace(best_letter,'',1)
print(total)