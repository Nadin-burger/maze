"""只处理路线规划，不管格子怎么走"""
import random

def dig(arr, now):
    arr[now[0]][now[1]] = '1'
    # 四个方向
    ds = ([(2,0), (-2,0), (0,2), (0,-2)])
    random.shuffle(ds)
    for d in ds:
        nb = (now[0]+d[0], now[1]+d[1])
        if (0 <= nb[0] < arr.shape[0] and
            0 <= nb[1] < arr.shape[1] and
            arr[nb[0]][nb[1]] == '0'):
            
            arr[(now[0]+nb[0])//2][(now[1]+nb[1])//2] = '1'
            dig(arr, nb)