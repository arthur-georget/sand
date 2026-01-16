from random import choice
from time import sleep

sea_spray = ("_",",","*",".","◦","★","˚","｡","⋆","-","~","`","^")
time_wave_1 = (0.99,0.98,0.95,0.91,0.86,0.79,0.69,0.57,0.43,0.43,0.43)
spatial_waves = ((1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,-1,-1,-2,-2,-2,-2,-2,-2,-1,-1,0,0),
                 (1,1,1,2,2,2,2,1,1,0,0,-1,-1,-2,-2,-2,-2,-1,-1,0,0,1,1,1,1,0,0,-1,-1,-1,-1,-1,-1,0,0,-1,-1,-1,-1,-1,-1))

sand = [["◦" for i in range(40)] for j in range(20)]

#print(sand)

while True:
    try:    
        for w in range(0,len(spatial_waves)):    
            for i in range(0,round(len(sand)/2)):
                for j in range(len(sand[i])):
                    if i+spatial_waves[w][j] > 0:
                        sand[i+spatial_waves[w][j]][j] = choice(sea_spray)
                    else:
                        sand[i][j] = choice(sea_spray)
                sleep(time_wave_1[-i])
                printable_sand = ""
                for sandline in sand:
                    for grain in sandline:
                        printable_sand += (''.join(grain))
                    printable_sand += "\n"
                print(printable_sand, end='\r')

        for i in range(round(len(sand)/2),0,-1):
            for j in range(len(sand[i])):
                if i+spatial_waves[w][j] > 0:
                    sand[i+spatial_waves[w][j]][j] = "˚"
                else:
                    sand[i][j] = "˚"
            sleep(time_wave_1[-i])
            printable_sand = ""
            for sandline in sand:
                for grain in sandline:
                    printable_sand += (''.join(grain))
                printable_sand += "\n"

            print(printable_sand, end='\r')
    except KeyboardInterrupt:
        exit()