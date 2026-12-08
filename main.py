import build 
import walk
import disarr

arr_num = 51
arr = build.RemindMaze(arr_num)
# build.RandWhite(arr)

now =[1, 1]
walk.dig(arr, now)

disarr.Disarr(arr)