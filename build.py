"""只处理格子怎么画，不管理怎么走"""
import numpy as np
import random



def RandWhite(arr: np.ndarray):
    """随机空白"""

    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            rand = random.randint(1, 3)
            if rand // 2 == 0:
                arr[i][j] = 0
            else:
                arr[i][j] = 1

        
def RemindMaze(num: int) -> np.ndarray:
    """
    初始化迷宫
    0 = 迷雾
    1 = 通路
    2 = 墙壁
    """
    arr = np.full((num, num), '0', dtype=str)
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            if i % 2 == 0 or j % 2 == 0:
                arr[i][j] = 2
    
    return arr

if __name__ == "__main__":
    result = RemindMaze(10)
    print(result)