"""
testFile = open("testday1.txt", "r")
testInput = testFile.read()
"""
with open("day1data.txt") as res:
    lines = res.readlines()


counter = 0
zero = 50

    

for line in lines:
    num = int(line[1:])
    if num>100:
        counter = counter + (int(num/100))
        print(f"numCorrection {line}")
    
    num = num % 100

    if(line[0] == "L"): num = -int(num)
    pastZero = zero
    zero = zero + num

    if ((pastZero is not 0 and zero<0) or (pastZero is not 100 and zero>100)):
        counter=counter+1
    if (zero == 0 or zero == 100):
        counter=counter+1
    
    zero = zero % 100
    

    print(num, "\t" ,zero, "\t",counter)
print(counter)
#testFile.close()
