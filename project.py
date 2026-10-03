import numpy as np
import random

# num = int(input("输入迷宫的大小，以正方形边长为准："))

def Setstep(now, arr, num) -> int:
    """
    确定方向
    :param now: 现在的位置
    :param arr: 矩阵本体
    :param num: 矩阵的大小
    0: 向下
    1: 向左
    2: 向右
    """
    down = 0
    left = 0
    
    step = random.randint(0, 2)
    if step == 0:
        down = 1
    elif step == 1:
        left = 1
    else:
        left = -1
    
    # print(f"{left} + {down}")
    
    if now[0] + down == 0 or now[0] + down == num - 1 or now[1] + left == 0 or now[1] + left == num - 1:
        Setstep(now, arr, num)
    else:
        now[0] += down
        now[1] += left
    print(now)
    return now

def RandWhite():
    """随机空白"""
    rand = random.randint(1, 3)
    if rand // 2 == 0:
        arr[i][j] = 0
    else:
        arr[i][j] = 1

num = 10
now = [1, 1]

arr = np.full((num, num), '', dtype=str)



for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        if i == 0 or i == num - 1:
            arr[i][j] = '-'
        elif j == 0 or j == num - 1:
            arr[i][j] = '|'
        else:
            RandWhite()


arr[0][1] = ' '
arr[1][1] = " "
arr[num-1][num-2] = ' '
    

while now[0] != num - 2 or now[1] != num - 2:
    now = Setstep(now, arr, num)
    arr[now[0]][now[1]] = " "
# print(step)

for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        print(arr[i][j], end='')
    print()
    
print(now)