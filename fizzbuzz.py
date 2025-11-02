
#fizzbuzz
numb=int(input('insert number?'))  
if (numb%5==0 and numb%3==0):
    print('fizz buzz')
elif(numb%3==0):
    print('fizz')
elif(numb%5==0):
    print('buzz')
else:
    print('num')