import math
import time

from questions import Reading1Hi
from questions import Reading2H

from questions import Math1Hi
from questions import Math2H

zScore_Probabilities = [] # tuple of z-scores and p's
zScore_Derivatives = [] # derivatives

meanConst = 50
sdConst = 10

veryEasyWrong = 0 # z < -1.7
easyWrong = 0 # -1.7 < z < -0.4
mediumWrong = 0 # -0.4 < z < 0.4
hardWrong = 0 # 0.4 < 1.7
veryHardWrong = 0 # z > 1.7

counter = 0
startTime = time.perf_counter()

e = math.e
def irt(z, a, b, c):
    num = 1-c
    exp = -a * (z-b)
    denom = 1+(e**exp)

    return c + (num/denom)

def ln(x):
    return math.log(x) # defaults to base e

def z_score(x, mean, sd):
    return (x-mean)/sd

def xValueSdZ(z, sd, mean):
    return (z*sd) + mean


def likelihoodFunction(module):
    # go from z-scores -3.5 to 3.5
    for q in module:
        u = q[3]
        if q[1] < -1.7 and u == 0:
            global veryEasyWrong; veryEasyWrong += 1
        elif q[1] >= -1.7 and q[1] < -0.4 and u==0:
            global easyWrong; easyWrong += 1
        elif q[1] >= -0.4 and q[1] < 0.4 and u==0:
            global mediumWrong; mediumWrong += 1
        elif q[1] >= 0.4 and q[1] < 1.7 and u==0:
            global hardWrong; hardWrong += 1
        elif q[1] >= 1.7 and q[1] < 99999 and u==0:
            global veryHardWrong; veryHardWrong += 1

    z = -3.5
    while z <= 3.5:
        sum = 0

        
        alrIterated = False
        for q in module:
            u = q[3]
            
            p = irt(z, q[0], q[1], q[2])

            addend = u*ln(p) + (1-u)*ln(1-p)
            sum += addend
            if alrIterated == False:
                alrIterated = True

                if q[1] > 1.7:
                    print('yes')

                


            global counter
            counter += 1
            # time.sleep(0.000025)
            print(f"Iterating through question {q}, counter {counter}")
            

        zScore_Probabilities.append((z, sum))
        z+=0.01
    


def limitDef(x1, y1, x2, y2):
    y = y2-y1
    x = x2-x1
    return [y/x, (x1+x2)/2]

def areaBelow(z):
    return 0.5 * (1 + math.erf(z/(2**0.5)))

likelihoodFunction(Reading1Hi)
# likelihoodFunction(Reading2H)

# find the absolute max
# for now, just loop through and return highest
def absMaxLoop(msg):
    highestZ = -1000
    highestProb = -1000
    for item in zScore_Probabilities:
        global counter
        counter += 1
        # time.sleep(0.000025)

        z = round(item[0], 2)
        p = round(item[1], 2)
        if msg:
            print(f"Checking pair ({z}, {p}), current counter {counter}")

        
        # print(f"The z-score {z} ({int(xValueSdZ(z, 100, 500))}) has a probability of {p}")

        if item[1] > highestProb:
            # print(f"surpassed highest prob of {highestProb}")
            highestProb = item[1]
            highestZ = item[0]


    return (highestZ, highestProb)

# print(absMaxLoop()[0], absMaxLoop()[1])

# make integer, then multiply by 10, then cap/floor if needed

# determine their SAT score for that section
print()
init = int(xValueSdZ(absMaxLoop(False)[0], sdConst, meanConst))
print(f"Z-Score: {round(absMaxLoop(True)[0], 2)}")
# print(f"Unrestricted: {init*10}")
init *= 10
init = 800 if init >= 800 else init
init = 200 if init <= 200 else init
print()
print(f"Section Score: {init}")
print(f"Z-score Percentile: {round(areaBelow(absMaxLoop(False)[0])*100, 2)}%")


print()
print(f"Very Easy (b < -1.7) : {veryEasyWrong} wrong")
print(f"Easy (-1.7 ≤ b < -0.4) : {easyWrong} wrong")
print(f"Medium (-0.4 ≤ b < 0.4) : {mediumWrong} wrong")
print(f"Hard (0.4 ≤ b < 1.7) : {hardWrong} wrong")
print(f"Very Hard (b ≥ 1.7) : {veryHardWrong} wrong")

print()
print(f"Computations/Comparisons: {counter}")

endTime = time.perf_counter()
print(f"\nRan for {endTime-startTime:.3f} seconds")