import build 
import walk
import disarr
import sys

sys.setrecursionlimit(10000)

arr_num = 111
arr = build.RemindMaze(arr_num)
# build.RandWhite(arr)

now =[1, 1]
walk.dig(arr, now)

disarr.Disarr(arr)