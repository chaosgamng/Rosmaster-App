#!/usr/bin/env python3
#coding=utf-8
import time

import sys

sys.path.append('/home/jetson/Rosmaster-App/py_install_V3.3.1/Rosmaster_Lib')
from Rosmaster_Lib import Rosmaster

bot = Rosmaster()
# 蜂鸣器自动响100毫秒后关闭 
# 蜂鸣器开关，on_time=0：关闭，on_time=1：一直响，
# on_time>=10：响xx毫秒后自动关闭（on_time是10的倍数）。
# The buzzer automatically beeps for 100 milliseconds before turning off
# Buzzer switch, on_time=0: off, on_time=1: keeps ringing
# On_time >=10: automatically closes after xx ms (on_time is a multiple of 10).
on_time = 100
bot.set_beep(on_time)
time.sleep(1) # 延迟退出cell

# 蜂鸣器自动响300毫秒后关闭
# 蜂鸣器开关，on_time=0：关闭，on_time=1：一直响，
# on_time>=10：响xx毫秒后自动关闭（on_time是10的倍数）。
# The buzzer automatically beeps for 300 milliseconds before turning off
# Buzzer switch, on_time=0: off, on_time=1: keeps ringing
# On_time >=10: automatically closes after xx ms (on_time is a multiple of 10).

on_time = 300
bot.set_beep(on_time)
time.sleep(1) # 延迟退出cell

# 蜂鸣器一直响
# 蜂鸣器开关，on_time=0：关闭，on_time=1：一直响，
# on_time>=10：响xx毫秒后自动关闭（on_time是10的倍数）。
# The buzzer kept going
# Buzzer switch, on_time=0: off, on_time=1: keeps ringing
# On_time >=10: automatically closes after xx ms (on_time is a multiple of 10).

on_time = 1
bot.set_beep(on_time)
time.sleep(1) # 延迟退出cell

# 蜂鸣器关闭
# 蜂鸣器开关，on_time=0：关闭，on_time=1：一直响，
# on_time>=10：响xx毫秒后自动关闭（on_time是10的倍数）。
# The buzzer is off
# Buzzer switch, on_time=0: off, on_time=1: keeps ringing
# On_time >=10: automatically closes after xx ms (on_time is a multiple of 10).

on_time = 0
bot.set_beep(on_time)
time.sleep(1) # 延迟退出cell

del bot