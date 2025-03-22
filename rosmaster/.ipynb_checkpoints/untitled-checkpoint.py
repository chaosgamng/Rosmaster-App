# 速度控制
g_speed_ctrl_xy = 100
g_speed_ctrl_z = 100
g_motor_speed = [0, 0, 0, 0]
g_car_stabilize_state = 0


# 阿克曼小车参数
AKM_DEFAULT_ANGLE = 90
AKM_LIMIT_ANGLE = 45
AKM_PWMSERVO_ID = 1

g_akm_def_angle = 90
g_akm_ctrl_state = 0

# TCP未接收命令超时计数
g_tcp_except_count = 0

g_motor_speed = [0, 0, 0, 0]
g_bot = Rosmaster()


def ctrl_car_x3(state):
    if state == 0:
        g_bot.set_car_run(0, g_car_stabilize_state)
    elif state == 5 or state == 6:
        speed = int(g_speed_ctrl_z)
        g_bot.set_car_run(state, speed)
    else:
        speed = int(g_speed_ctrl_xy)
        g_bot.set_car_run(state, 10, g_car_stabilize_state)
ctrl_car_x3(5)
ctrl_car_x3(0)