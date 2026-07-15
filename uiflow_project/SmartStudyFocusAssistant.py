"""
Smart Study & Focus Assistant

MicroPython source generated from the UIFlow project.

Original UIFlow project:
SmartStudyFocusAssistant.m5f

Developed as part of the Internet of Things course at
Hof University of Applied Sciences.
"""
from m5stack import *
from m5ui import *
from uiflow import *
from hardware import sdcard
import time
import wifiCfg
import json

import imu
import urequests
from flow import ezdata
from libs.json_py import *
import unit


setScreenColor(0x222222)
env3_0 = unit.get(unit.ENV3, unit.PORTA)
pir_1 = unit.get(unit.PIR, unit.PORTC)
angle_2 = unit.get(unit.ANGLE, unit.PORTB)




study_start_time = None
last_motion_time = None
log_mode = None
paused = None
session_finished = None
saved_elapsed_time = None
final_focus_score = None
elapsed_time = None
status = None
final_elapsed_time = None
focus_score = None
consistency_score = None
presence_score = None
json_log = None
final_message = None
sd_log_text = None
sd_enabled = None
angle_val = None
session_minutes = None
session_time_ms = None
time_diff = None
x = None
y = None
z = None
movement = None
stability_score = None
temp = None
hum = None
comfort_score = None
quote_json = None

imu0 = imu.IMU()
wifiCfg.autoConnect(lcdShow=False)

label0 = M5TextBox(6, 31, "Focus:", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
title0 = M5Title(title="             Smart Study & Focus Assistant", x=3, fgcolor=0x3a3232, bgcolor=0xffc200)
label_focus = M5TextBox(6, 55, "Focus: ---", lcd.FONT_DejaVu24, 0xFFFFFF, rotate=0)
label1 = M5TextBox(172, 31, "Status:", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label_status = M5TextBox(172, 61, "Status: ---", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label_temp = M5TextBox(79, 124, "Temp: --", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label2 = M5TextBox(6, 124, "Temp:", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label_hum = M5TextBox(76, 150, "Hum: --", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label3 = M5TextBox(6, 150, "Hum:", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label_session = M5TextBox(257, 124, "Session: --", lcd.FONT_Ubuntu, 0xFFFFFF, rotate=0)
label4 = M5TextBox(172, 124, "Session:", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label_time = M5TextBox(257, 150, "Time: --", lcd.FONT_Ubuntu, 0xFFFFFF, rotate=0)
label5 = M5TextBox(162, 150, "  Time:", lcd.FONT_DejaVu18, 0xFFFFFF, rotate=0)
label6 = M5TextBox(14, 193, "Presence:", lcd.FONT_Default, 0xFFFFFF, rotate=0)
final_msg = M5TextBox(59, 167, "final_msg", lcd.FONT_DejaVu24, 0xFFFFFF, rotate=0)
lablel_pres = M5TextBox(30, 214, "presence:--", lcd.FONT_Default, 0xFFFFFF, rotate=0)
label7 = M5TextBox(131, 193, "Stability:", lcd.FONT_Default, 0xFFFFFF, rotate=0)
label_stab = M5TextBox(141, 214, "stability:--", lcd.FONT_Default, 0xFFFFFF, rotate=0)
label8 = M5TextBox(229, 193, "Comfort:", lcd.FONT_Default, 0xFFFFFF, rotate=0)
label_com = M5TextBox(246, 214, "comfort:--", lcd.FONT_Default, 0xFFFFFF, rotate=0)
line0 = M5Line(M5Line.PLINE, 3, 99, 73, 99, 0xFFFFFF)
line1 = M5Line(M5Line.PLINE, 72, 99, 142, 99, 0xFFFFFF)
line2 = M5Line(M5Line.PLINE, 142, 99, 210, 99, 0xFFFFFF)
line3 = M5Line(M5Line.PLINE, 210, 99, 280, 99, 0xFFFFFF)
line4 = M5Line(M5Line.PLINE, 279, 99, 348, 99, 0xFFFFFF)
image0 = M5Img(270, 21, "res/book.png", True)

import math



def buttonA_wasPressed():
  global study_start_time, last_motion_time, log_mode, paused, session_finished, saved_elapsed_time, final_focus_score, elapsed_time, status, final_elapsed_time, focus_score, consistency_score, presence_score, json_log, final_message, sd_log_text, sd_enabled, angle_val, session_minutes, session_time_ms, time_diff, x, y, z, movement, stability_score, temp, hum, comfort_score, quote_json
  study_start_time = time.ticks_ms()
  last_motion_time = time.ticks_ms()
  session_finished = 0
  final_focus_score = 0
  final_elapsed_time = 0
  saved_elapsed_time = 0
  elapsed_time = 0
  focus_score = 0
  presence_score = 100
  consistency_score = 100
  status = 'STARTED'
  rgb.setColorAll(0x33ff33)
  speaker.setVolume(5)
  speaker.sing(262, 1)
  pass
btnA.wasPressed(buttonA_wasPressed)

def buttonC_wasPressed():
  global study_start_time, last_motion_time, log_mode, paused, session_finished, saved_elapsed_time, final_focus_score, elapsed_time, status, final_elapsed_time, focus_score, consistency_score, presence_score, json_log, final_message, sd_log_text, sd_enabled, angle_val, session_minutes, session_time_ms, time_diff, x, y, z, movement, stability_score, temp, hum, comfort_score, quote_json
  if session_finished == 1:
    pass
  elif log_mode == 0:
    log_mode = 1
    speaker.sing(330, 1/4)
    rgb.setColorAll(0xcc33cc)
  else:
    log_mode = 0
    speaker.sing(262, 1/4)
  pass
btnC.wasPressed(buttonC_wasPressed)

def buttonB_wasPressed():
  global study_start_time, last_motion_time, log_mode, paused, session_finished, saved_elapsed_time, final_focus_score, elapsed_time, status, final_elapsed_time, focus_score, consistency_score, presence_score, json_log, final_message, sd_log_text, sd_enabled, angle_val, session_minutes, session_time_ms, time_diff, x, y, z, movement, stability_score, temp, hum, comfort_score, quote_json
  if paused == 0:
    paused = 1
    saved_elapsed_time = elapsed_time
    status = 'PAUSED'
    rgb.setColorAll(0x33ccff)
    speaker.setVolume(5)
    speaker.sing(494, 1)
  else:
    paused = 0
    study_start_time = (time.ticks_ms()) - saved_elapsed_time
    last_motion_time = time.ticks_ms()
    status = 'RESUMED'
    rgb.setColorAll(0x33ff33)
    speaker.setVolume(5)
    speaker.sing(494, 1)
  pass
btnB.wasPressed(buttonB_wasPressed)


sdcard.SDCard(20000000)
wifiCfg.doConnect('FRITZ!Box 7530_ID042', '61881106818780023617')
if wifiCfg.wlan_sta.isconnected():
  label_status.setText('WiFi OK')
else:
  label_status.setText('No WiFi')
study_start_time = time.ticks_ms()
last_motion_time = time.ticks_ms()
focus_score = 0
consistency_score = 100
paused = 0
final_elapsed_time = 0
final_focus_score = 0
session_finished = 0
log_mode = 0
json_log = json.loads('{}')
final_message = ''
sd_log_text = ''
sd_enabled = 1
while True:
  if session_finished == 1:
    status = 'FINISHED'
    label_status.setText(str(status))
    label2.hide()
    label_temp.hide()
    label3.hide()
    label_hum.hide()
    label4.hide()
    label_session.hide()
    label5.hide()
    label_time.hide()
    lablel_pres.hide()
    label7.hide()
    label_stab.hide()
    label8.hide()
    label_com.hide()
    final_msg.show()
  elif paused == 1:
    status = 'PAUSED'
    label_status.setText(str(status))
    wait(1)
  elif log_mode == 1:
    label_focus.setText('LOG VIEW')
    label_status.setText('Press C return')
    label2.hide()
    label3.hide()
    label_hum.hide()
    label4.hide()
    label_session.hide()
    label5.hide()
    label6.hide()
    lablel_pres.hide()
    label7.hide()
    label_stab.hide()
    label8.hide()
    label_com.hide()
    if sd_enabled == 1:
      # This makes Error because there is no SD card inserted
      with open('/sd/session_log.json', 'r') as fs:
        sd_log_text = fs.read()
      label_temp.setText('SD Log: ')
      label_time.setText(str(sd_log_text))
    else:
      label_temp.setText('SD disabled')
      label_time.setText('Insert SD card')
  else:
    label2.show()
    label_temp.show()
    label3.show()
    label_hum.show()
    label4.show()
    label_session.show()
    label5.show()
    label_time.show()
    label6.show()
    lablel_pres.show()
    label7.show()
    label_stab.show()
    label8.show()
    label_com.show()
    final_msg.hide()
    angle_val = angle_2.read()
    session_minutes = round((angle_val / 1024) * (60 - 1) + 1)
    session_time_ms = session_minutes * 60000
    if (pir_1.state) == 1:
      last_motion_time = time.ticks_ms()
    time_diff = (time.ticks_ms()) - last_motion_time
    if time_diff < 60000:
      presence_score = 100
    elif time_diff < 180000:
      presence_score = 50
    else:
      presence_score = 0
    x = imu0.acceleration[0]
    y = imu0.acceleration[1]
    z = imu0.acceleration[2]
    movement = math.fabs(x) + math.fabs(y) + math.fabs(z)
    if movement < 1.2:
      stability_score = 100
    elif movement < 2:
      stability_score = 60
    else:
      stability_score = 20
    temp = env3_0.temperature
    hum = env3_0.humidity
    if temp >= 20 and temp <= 24 and hum >= 40 and hum <= 60:
      comfort_score = 100
    elif temp >= 18 and temp <= 26:
      comfort_score = 70
    else:
      comfort_score = 30
    if presence_score == 0:
      consistency_score = 30
    else:
      consistency_score = 100
    focus_score = 0.4 * presence_score + 0.3 * stability_score + 0.2 * comfort_score + 0.1 * consistency_score
    elapsed_time = (time.ticks_ms()) - study_start_time
    if elapsed_time >= session_time_ms:
      final_focus_score = focus_score
      final_elapsed_time = elapsed_time
      status = 'Session Finished'
      try:
        req = urequests.request(method='GET', url='https://zenquotes.io/api/random', headers={})
        quote_json = json.loads((req.text))
        gc.collect()
        req.close()
      except:
        quote_json = 'Stay focused and keep learning.'
      ezdata.setData('UsbzZXSPkVEzgYwTb11Ho2Cy4YgIvK4x', 'focus score', final_focus_score)
      ezdata.setData('UsbzZXSPkVEzgYwTb11Ho2Cy4YgIvK4x', 'study_minutes', round(elapsed_time / 60000))
      ezdata.setData('UsbzZXSPkVEzgYwTb11Ho2Cy4YgIvK4x', 'status', status)
      set_json_elements(json_log, 'focus_score', final_focus_score)
      set_json_elements(json_log, 'elapsed_minutes', round(final_elapsed_time / 60000))
      set_json_elements(json_log, 'temperature', temp)
      set_json_elements(json_log, 'humidity', hum)
      set_json_elements(json_log, 'presence_score', presence_score)
      set_json_elements(json_log, 'stability_score', stability_score)
      set_json_elements(json_log, 'comfort_score', comfort_score)
      set_json_elements(json_log, 'status', status)
      if sd_enabled == 1:
        # This makes Error because there is no SD card inserted
        with open('/sd/session_log.json', 'a') as fs:
          fs.write(str((str((json.dumps(json_log))) + str('\n'))))
      else:
        sd_log_text = 'SD disabled'
      session_finished = 1
      if final_focus_score >= 80:
        final_msg.setText('Excellent Focus!')
        final_msg.setColor(0x33ff33)
        label6.setText(str(quote_json))
      elif final_focus_score >= 50:
        final_msg.setText('Good Work!')
        final_msg.setColor(0xff9900)
        label6.setText(str(quote_json))
      else:
        final_msg.setText('Try Again!')
        final_msg.setColor(0xff0000)
        label6.setText(str(quote_json))
      rgb.setColorAll(0xff0000)
      speaker.setVolume(5)
      speaker.sing(262, 1/2)
      speaker.sing(330, 1/2)
      speaker.sing(392, 1/2)
      speaker.sing(523, 1)
      wait(1)
      label_focus.setText(str(final_focus_score))
      label_status.setText(str(status))
      label2.hide()
      label_temp.hide()
      label3.hide()
      label_hum.hide()
      label4.hide()
      label_session.hide()
      label5.hide()
      label_time.hide()
      lablel_pres.hide()
      label7.hide()
      label_stab.hide()
      label8.hide()
      label_com.hide()
    else:
      if focus_score >= 80:
        rgb.setColorAll(0x33ff33)
      elif focus_score >= 50:
        rgb.setColorAll(0xff6600)
      else:
        rgb.setColorAll(0xcc0000)
    if focus_score >= 80:
      status = 'FOCUSED'
      label_status.setColor(0x33ff33)
    elif focus_score >= 50:
      status = 'OK'
      label_status.setColor(0xff9900)
    else:
      status = 'DISTRACTED'
      label_status.setColor(0xff0000)
    label_focus.setText(str(focus_score))
    label_focus.setColor(0x3366ff)
    label_status.setText(str(status))
    label_temp.setText(str(temp))
    label_hum.setText(str(hum))
    label_session.setText(str((str(session_minutes) + str(' min'))))
    label_time.setText(str((str(round(elapsed_time / 60000)) + str(' min'))))
    lablel_pres.setText(str(presence_score))
    label_stab.setText(str(stability_score))
    label_com.setText(str(comfort_score))
    wait(1)
  wait_ms(2)
