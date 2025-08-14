# CSCI 2824 – Discrete Structures - Tower of Hanoi Final Project

  

# Project Authors:
- Roberto Sierra
- Alan Ayala


# Project Description:
- The Tower of Hanoi is one of many classic problems that are assigned in many computer science courses. You are given the task to write a program that simulates the real-life puzzle game, it involves a certain number of disks and 3 rods, with the goal of moving those disks to any other rod. There are rules that you must keep in mind with in order to win the game.


# Rules:
1. Only one disk may be moved at a time.
2. Each move involves taking the top disk from one stack and placing it on top of another stack.
3. No disk may be placed on top of a smaller disk.

# How to Run the Program:
- Using IDLE: Run the module by clicking "run module" at the top. 
- Not using IDLE: Open a terminal or command prompt and navigate to the folder where your script is saved. Run the program with the following command: python TOH.py
- When prompted, enter the number of disks you want to use. The UI will launch with rods and disks displayed. The program will automatically solve the puzzle step-by-step. Follow along and click and drag each disk to each position.

# Run Time:
- Notation: O(2^n)
- (2^n) - 1
- Reason: In order to move n-number of disks, the function moves n-1 disks twice (to temp, to destination), including one move for the largest disk to create a base. Let's give an example:
1. 3 disks have 2 upper disks moving 3 times, this is because you can separate both disks to each rod and the smallest disk can then go on top of the medium disk (3).
2. The lowest disk can move once due to free space (1).
3. The 2 upper disks then move 3 times again on top of the lower one (3).
- Therefore: 3 + 1 + 3 = (2^3) - 1 = 7 moves.

# Who Worked on What:
- (Roberto) I have worked on creating the code skeleton to give a visual of how it should look like, then implemented the recursion code, printing messages, making if statments, etc. Most of the TOH function inside, including the outside where we call it at the end of the file to ensure compatibility with the terminal and the Turtle UI was created by me. The TOH function is where the disks move to the appropriate rods automatically and displaying their moves though the recursion process.
- (Alan) I created the base as well as the three rods. I created the drag() function that allows for each turtle (disk) to be moved individually. Additionally, I developed the DISK() function, which dynamically creates and positions disks based on the user input. It centers each disk on the rod and stacks them vertically, scaling their size and position to accurately reflect the Tower of Hanoi structure. 
