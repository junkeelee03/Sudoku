
from tkinter import *
from tkinter import ttk
import random
import time

size = 9


def check_row(row, number): 
    for i in range(len(row)): # only checks numbers before 
        if number == row[i]: # checks each number in the row 
            return False 
        else: 
            i += 1
    return True # if there's no duplicate in the row  


def check_column(matrix, number, x): 
    for line in matrix: # repeats for every row
        if number == line[x]: # checks each number in the column, where line is the row and x is the column
            return False 
    return True # if there's no duplicate 


def check_box(matrix, new_line, num, x, y): 
    if x % 3 == 0: # Testing the 1, 4, 7 column 
        if y % 3 == 1: # 2, 5, 8 row 
            if num == matrix[y-1][x] or num == matrix[y-1][x+1] or num == matrix[y-1][x+2]:
                return False 
        elif y % 3 == 2: # 3, 6, 9 row 
            if num == matrix[y-1][x] or num == matrix[y-1][x+1] or num == matrix[y-1][x+2] or num == matrix[y-2][x] or num == matrix[y-2][x+1] or num == matrix[y-2][x+2]: 
                return False 
        else: 
            return True
    elif x % 3 == 1: # 2, 5, 8 column 
        if y % 3 == 1: # 2, 5, 8 row
            if  num == matrix [y-1][x+1] or num == matrix [y-1][x] or num == matrix [y-1][x-1]: 
                return False
        elif y % 3 == 2: # 3, 6, 9 row
            if num == matrix [y-1][x+1] or num == matrix [y-1][x] or num == matrix [y-1][x-1] or num == matrix [y-2][x+1] or num == matrix [y-2][x] or num == matrix [y-2][x-1] or num == matrix [y-1][x+1]: 
                return False
    elif x % 3 == 2: # 3, 6, 9 column 
        if y % 3 == 1: # 2, 5, 8 row
            if  num == matrix [y-1][x] or num == matrix [y-1][x-1] or num == matrix [y-1][x-2]: 
                return False
        elif y % 3 == 2: # 3, 6, 9 row
            if  num == matrix [y-1][x] or num == matrix [y-1][x-1] or num == matrix [y-1][x-2] or num == matrix [y-2][x] or num == matrix [y-2][x-1] or num == matrix [y-2][x-2]: 
                return False
    

def check_number(matrix, new_line, number): 
    x = len(new_line) # position of the number BEFORE the position where the new number in question is going, i.e. x-1
    y = len(matrix) # position of the list BEFORE the new one, i.e. y-1
    if y == 0:
        if check_row (new_line, number) == False:
            return False
        else:
            return True
    else: 
        TorF = check_row(new_line, number) and check_column (matrix, number, x) and check_box(matrix, new_line, number, x, y)
        if TorF == False: 
            return False 
        else: 
            return True 
         

def sudoku_main(): 
    matrix = [] # create matrix
    start_time = time.time() # time counter so it doesn't loop infinitely 
    
    for i in range(size): # 9 times 
        new_row = [] # create row 
        numbers = list(range(1, size + 1)) # list of numbers 1-9
        
        while len(new_row) != size: # until we reach 9 numbers
            number = random.choice(numbers) # choose random number from 1-9 
            repeat_counter = 0 # counter so that it doesn't loop infinitely
        
            while not check_number(matrix, new_row, number): 
                number = random.choice(numbers) # chooses new number
                repeat_counter += 1 
                
                if repeat_counter == 20: # if it has taken too many tries
                    new_row = []
                    break 
                
                if time.time() - start_time > 2: # if it has taken too much time i.e 0.5 secs
                    new_row = [] 
                    matrix = [] 
                    numbers = list(range(1, size + 1)) # list of numbers 1-9 
                    break 
            else: # if successful: 
                new_row.append(number) 
                
        matrix.append(new_row) # once 9 numbers in a row are filled: 
        print(new_row)
        
    
sudoku_main() 

    
