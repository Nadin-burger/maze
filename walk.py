"""只处理路线规划，不管格子怎么走"""
import random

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
    
    step = random.randint(0, 3)
    if step == 0:
        down = 1
    elif step == 3:
        down = -1
    elif step == 1:
        left = 1
    else:
        left = -1
    
    # print(f"{left} + {down}")
    
    num_arr = arr[now[0]][now[1]]
    now_down = now[0] + down
    now_left = now[0] + left

    match num_arr:
        case 0:
            now[0] += down
            now[1] += left
        case _:
            Setstep(now, arr, num)
    
    if now[0] + down == 0 or now[0] + down == num - 1 or now[1] + left == 0 or now[1] + left == num - 1:
        Setstep(now, arr, num)
    else:
        CheckWay(now, arr)
        # 此分界线上面禁止改变 now arr num的值
        # ==========================================================
        now[0] += down
        now[1] += left
    print(now)
    return now

def CheckWay(now, arr):
    if arr[now[0]][now[1]] == " ":
        Setstep()