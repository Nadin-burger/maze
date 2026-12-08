"""专门用于打印数组"""
import numpy as np

def Disarr(arr):
    arr[0][1] = " "
    arr[-1][-2] = " "
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            if arr[i][j] != '1':
                print(arr[i][j], end="")
            else:
                print(" ", end="")
        print()