import numpy as np


def smooth(s):
    """時間比例 → 平滑進度（開頭結尾慢、中間快）"""
    return 3 * s**2 - 2 * s**3


def trajectory(q_start, q_end, T, t):
    """給時間 t，回傳三個關節的角度"""
    s = t / T          # 時間走了幾成
    if s > 1:
        s = 1          # 超過總時間就停在終點
    return q_start + (q_end - q_start) * smooth(s)


if __name__ == "__main__":
    q_start = np.array([0, 0, 0])      # 起點：三個關節都是 0 度
    q_end = np.array([90, 45, -60])    # 終點
    T = 2.0

    for t in [0, 0.5, 1.0, 1.5, 2.0, 3.0]:
        q = trajectory(q_start, q_end, T, t)
        print("t =", t, "秒：", np.round(q, 1))