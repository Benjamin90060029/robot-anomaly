import time
import numpy as np
import pybullet as p
from trajectory import trajectory

#open pybullet
p.connect(p.GUI)
robot = p.loadURDF("arm.urdf", useFixedBase = True)

#setup script
q_start = np.array([0, 0, 0])
q_end = np.array([90, 45, -60])
T = 2.0

#time setting
dt = 1/240
start_time = time.time()

while p.isConnected():
    t= time.time() - start_time

    q_deg = trajectory(q_start, q_end, T, t)
    q_rad = np.radians(q_deg) #換成弧度

    for j in range(3):       # j = 0,1,2 三個關節
        p.resetJointState(robot, j, q_rad[j]) #將角度給手臂

    p.stepSimulation()
    time.sleep(dt)
    t = t + dt

    if t > T + 10:
        start_time = time.time()

