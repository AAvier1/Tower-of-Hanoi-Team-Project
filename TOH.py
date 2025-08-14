# ** = Subject to change
import turtle

#UI Rod Setup**

t = turtle.Turtle()
colors = ['red', 'blue', 'green', 'purple', 'yellow', 'orange', 'black', 'grey']

#set pen width
t.width(5)

#Fill in shape with color
t.color('black', 'grey')

#Global Variables

basexpos = -330;
baseypos = -160;
subf = 250;

#Game state(base and rods)
t.penup()
t.setpos(basexpos, baseypos)
t.pendown()

t.begin_fill()
for i in range(2):
    t.forward(650)
    t.right(90)
    t.forward(50)
    t.right(90)
t.end_fill()

#Setting the position for rods

t.penup()
t.setpos(-215, 100)
t.pendown()

#Creating all three Rod's
for i in range(3):
    t.begin_fill()
    for j in range(2):
        t.forward(15)
        t.right(90)
        t.forward(260)
        t.right(90)
    t.end_fill()
    #moving positon accross
    t.penup()
    t.forward(200)
    t.pendown()

    
#Drags the turtles or disks, instead of just dragging the first created disks. Multiple can be dragged
def drag(t):
    def handler(x,y):
        t.ondrag(None)
        t.goto(x,y)
        t.ondrag(handler)
    return handler

#Creates the disk
def DISK(disknum):
    #Our disk start at the very first rod
    rod1_x_center = -207
    base_y = -135
    
    #calculates how each rod is placed respectively to rod 1 and other disks
    disk_height = min(25, 250 // disknum)  

    max_stretch_len = 10
    min_visible_width = 40
    min_stretch_len = min_visible_width / 20
    
    #Each new disk created will be narrower than the previous
    stretch_step = (max_stretch_len - min_stretch_len) / max(disknum - 1, 1)

    turtles = []

    for i in range(disknum):
        disk = turtle.Turtle()
        disk.penup()
        #Disk attributes
        disk.shape('square')
        disk.color('Black', 'red')

        stretch_len = max_stretch_len - i * stretch_step
        #width, length
        disk.shapesize(1, stretch_len)
        #positions each disk
        x = rod1_x_center
        #vertically adjust each disk 
        y = base_y + i * disk_height
        
        #Being able to drag each disk
        disk.goto(x, y)
        disk.ondrag(drag(disk))
        turtles.append(disk)

    return turtles


#This is the setup, if you want to change the length and space between the rods feel free, but I'll leave it here for now **


def TOH(disks, source, destination, temp): #The function calls the number of disks, the source disk, destination of disk, and the temporary storage (3 rods in total)
    if disks > 1:
        TOH(disks-1, source, temp, destination)
        print(f"*Disk {disks}* moves from *{source}*, to *{destination}*.") #Prints out the moves with f (format) grabbing the names of the function being called outside.
        print("-------------------------------------------")
        TOH(disks-1, temp, destination, source)
        #I first move the top n-1 disks into the temporary rod, then move the biggest disk into the destination rod, then move the n-1 disks into the destination rod where the big one is.
    else:
         print(f"*Disk {disks}* moves from *{source}*, to *{destination}*.") #Else, if 1, print that to move to the next rod, base case.
         print("-------------------------------------------")


while True:
    try:
        userinput = int(input("Enter the number of disks: ")) #User input of the number of disks that would like to be added on the rods
        if userinput < 1: #Edge Case where if there is less than 1 disk, it will not work
            print("There are no disks, please insert at least 1.")
        else:
            break #else the loop breaks and the function contiues
    except ValueError: #Specal case where the user does not put a number, ValueError helps recieve the right kind of argument (int)
        print("Your input must be an integer greater than 1. Try again.") #Asks to try again

disks = DISK(userinput)

print("--Start--")
print("-------------------------------------------")
TOH(userinput,'Rod 1','Rod 2','Rod 3') #Calling the function.
print(f"--End--") #Print end when done.

turtle.done()
