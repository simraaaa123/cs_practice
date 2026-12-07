seats = ['1A','1B','1C','1D','1E','1F','2A','2B','2C','2D','2E','2F','3A','3B','3C','3D','3E','3F','4A','4B','4C','4D','4E','4F']

empty_seats = []
def booking (number_of_seats):
    for i in range(number_of_seats):
        seat_number= input('enter seat number')
        if seat_number in empty_seats:
            print('sorry,please pick a different seat')
        
        if seat_number not in empty_seats:
            empty_seats.append(seat_number)
            print ('booked',seat_number)
    return

        
number_of_seats = int(input('enter number of seats you want to book'))
print(booking(number_of_seats))