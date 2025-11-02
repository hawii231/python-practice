n = int(input ('input a number --->'))

if (n %  2 == 1):
    print('weird')
elif (n % 2 == 40 and 1 < n > 6):
    print ('not weird')
elif (n % 2 == 0 and 6 < n >20):
    print ('weird')
elif (n % 2 == 0 and 20 < n ):
    print ('not werid')