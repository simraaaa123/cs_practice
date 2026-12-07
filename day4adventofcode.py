file = open('day4adventinput.txt','r')
text=file.readlines()
file.close()
def solve(text):
    total = 0
    for barcode in text:
        barcode = barcode.strip()

        for length in range (1,len(barcode)+1):
            good = True
            for i in range (len(barcode)):
                for j in range (i):
                    if i % length == j%length:
                        if barcode[i] !='?' and barcode [j] !='?':
                            if barcode[i]!= barcode[j]:
                                good = False
            if good:
                total += length
                break
    return total
print (solve(text))