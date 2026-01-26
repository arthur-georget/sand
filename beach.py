from tkinter import *
from tkinter import messagebox
import threading
import queue
from random import choice
from time import sleep

def beach(event,id,queue):
    SEA_SPRAY = ("_",",","*",".","◦","★","˚","｡","⋆","-","~","`","^")
    TIME_WAVE_1 = (0.50,0.49,0.475,0.455,0.43,0.395,0.345,0.285,0.215,0.215,0.215)
    SPACE_WAVES = ((1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,-1,-1,-2,-2,-2,-2,-2,-2,-1,-1,0,0),
                    (1,1,1,2,2,2,2,1,1,0,0,-1,-1,-2,-2,-2,-2,-1,-1,0,0,1,1,1,1,0,0,-1,-1,-1,-1,-1,-1,0,0,-1,-1,-1,-1,-1,-1))

    sand = [[" " for i in range(40)] for j in range(20)]

    #print(sand)

    while event.is_set():   
        for w in range(0,len(SPACE_WAVES)):    
            for i in range(0,round(len(sand)/2)):
                for j in range(len(sand[i])):
                    if i+SPACE_WAVES[w][j] > 0:
                        sand[i+SPACE_WAVES[w][j]][j] = choice(SEA_SPRAY)
                    else:
                        sand[i][j] = choice(SEA_SPRAY)
                sleep(TIME_WAVE_1[-i])
                printable_sand = ""
                for sandline in sand:
                    for grain in sandline:
                        printable_sand += (''.join(grain))
                    printable_sand += "\n"
                #print(printable_sand, end='\r')
                if not event.is_set():
                    break
                queue.put(printable_sand)
            if not event.is_set():
                    break
        if not event.is_set():
                    break

        for i in range(round(len(sand)/2),0,-1):
            for j in range(len(sand[i])):
                if i+SPACE_WAVES[w][j] > 0:
                    sand[i+SPACE_WAVES[w][j]][j] = " "
                else:
                    sand[i][j] = " "
            sleep(TIME_WAVE_1[-i])
            printable_sand = ""
            for sandline in sand:
                for grain in sandline:
                    printable_sand += (''.join(grain))
                printable_sand += "\n"
            if not event.is_set():
                break
            #print(printable_sand, end='\r')
            queue.put(printable_sand)

def window_exit():
    close = messagebox.askyesno("Exit?", "Are you sure you want to exit?")
    if close:
        event.clear()
        root.destroy()

def update_label(label):
    label.configure(text=queue.get())
    label.after(10, update_label, label)

event = threading.Event()
event.set()
queue = queue.Queue()
beach1 = threading.Thread(target=beach,args=(event,1,queue))
beach1.start()

# create root window
root = Tk()

# call window exit when window is closed to end the beach1 thread nicely
root.protocol("WM_DELETE_WINDOW", window_exit)   
# root window title and dimension
root.title("sand")
# Set geometry (widthxheight)
root.geometry('370x600')

# adding menu bar in root window
# new item in menu bar labelled as 'New'
# adding more items in the menu bar 
menu = Menu(root)
item = Menu(menu)
item.add_command(label='Chat')
menu.add_cascade(label='New', menu=item)
root.config(menu=menu)

lbl = Label(root, text = queue.get(), font='TkFixedFont')
lbl.grid()

update_label(lbl)

try:
    # all widgets will be here
    # Execute Tkinter
    root.mainloop()

except KeyboardInterrupt:
    event.clear()
    root.destroy()