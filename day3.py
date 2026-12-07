file = open ('d3adventcode.txt','r')
text = file.readlines()
file.close()

total = 0
for size in range(2,len(text)+1):
    for row in range(len(text)-size + 1):
        for col in range(len(text[0])- size + 1):
            if (text[row][col] == '#' and 
                text[row][col+size - 1]=='#' and 
                text[row+size - 1][col]=='#' and 
                text[row+size - 1][col+size-1]=='#'):
                total = total + 1 
print(total)
            

    

