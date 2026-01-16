from random import choice
from time import sleep
from math import sqrt, cos, sin
sea_spray = ["_",",","*",".","◦","★","˚","｡","⋆","-","~","`","^"]

sand = [["◦" for i in range(40)] for j in range(20)]

#print(sand)

while True:
    for i in range(0,round(len(sand)/2)):
        for j in range(len(sand[i])):
            sand[i][j] = choice(sea_spray)
        #print(i)
        sleep(2*(1-sqrt(((26)/(1+25*((cos(i/7))**2)))*(cos(i/7)))/2))
        printable_sand = ""
        for sandline in sand:
            for grain in sandline:
                printable_sand += (''.join(grain))
            printable_sand += "\n"
        print(printable_sand, end='\r')

    for i in range(round(len(sand)/2),0,-1):
        for j in range(len(sand[i])):
            sand[i][j]= "˚"
        #print(i)
        sleep(2*(1-sqrt(((26)/(1+25*((cos(i/7))**2)))*(cos(i/7)))/2))
        printable_sand = ""
        for sandline in sand:
            for grain in sandline:
                printable_sand += (''.join(grain))
            printable_sand += "\n"

        print(printable_sand, end='\r')