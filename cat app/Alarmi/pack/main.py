#Alarmi 0.1.0
#This app was created as a demonstration of the power of the PySapien Apps framework and how to use it properly.

alarmi_am = "PySapien/My Apps/Alarmi/bitmap/am.bmp"
alarmi_pm = "PySapien/My Apps/Alarmi/bitmap/pm.bmp"
alarmi_entertime = "PySapien/My Apps/Alarmi/bitmap/entertime.bmp"
alarmi_noampm = "PySapien/My Apps/Alarmi/bitmap/noampm.bmp"
alarmi_inner1 = "PySapien/My Apps/Alarmi/bitmap/inner1.bmp"
alarmi_inner2 = "PySapien/My Apps/Alarmi/bitmap/inner2.bmp"
alarmi_inner3 = "PySapien/My Apps/Alarmi/bitmap/inner3.bmp"
alarmi_inner4 = "PySapien/My Apps/Alarmi/bitmap/inner4.bmp"
alarmi_inner5 = "PySapien/My Apps/Alarmi/bitmap/inner5.bmp"
alarmi_inner6 = "PySapien/My Apps/Alarmi/bitmap/inner6.bmp"
alarmi_inner7 = "PySapien/My Apps/Alarmi/bitmap/inner7.bmp"
alarmi_inner8 = "PySapien/My Apps/Alarmi/bitmap/inner8.bmp"
alarmi_inner9 = "PySapien/My Apps/Alarmi/bitmap/inner9.bmp"
alarmi_inner0 = "PySapien/My Apps/Alarmi/bitmap/inner0.bmp"
alarmi_box = "PySapien/My Apps/Alarmi/bitmap/box.bmp"
alarmi_selectedbox = "PySapien/My Apps/Alarmi/bitmap/selectedbox.bmp"


#app functions
def draw_select_time(oled,selected,digit1,digit2,digit3,digit4,ampm,toptext):
    alarmi_am = "PySapien/My Apps/Alarmi/bitmap/am.bmp"
    alarmi_pm = "PySapien/My Apps/Alarmi/bitmap/pm.bmp"
    alarmi_entertime = "PySapien/My Apps/Alarmi/bitmap/entertime.bmp"
    alarmi_noampm = "PySapien/My Apps/Alarmi/bitmap/noampm.bmp"
    alarmi_inner1 = "PySapien/My Apps/Alarmi/bitmap/inner1.bmp"
    alarmi_inner2 = "PySapien/My Apps/Alarmi/bitmap/inner2.bmp"
    alarmi_inner3 = "PySapien/My Apps/Alarmi/bitmap/inner3.bmp"
    alarmi_inner4 = "PySapien/My Apps/Alarmi/bitmap/inner4.bmp"
    alarmi_inner5 = "PySapien/My Apps/Alarmi/bitmap/inner5.bmp"
    alarmi_inner6 = "PySapien/My Apps/Alarmi/bitmap/inner6.bmp"
    alarmi_inner7 = "PySapien/My Apps/Alarmi/bitmap/inner7.bmp"
    alarmi_inner8 = "PySapien/My Apps/Alarmi/bitmap/inner8.bmp"
    alarmi_inner9 = "PySapien/My Apps/Alarmi/bitmap/inner9.bmp"
    alarmi_inner0 = "PySapien/My Apps/Alarmi/bitmap/inner0.bmp"
    alarmi_box = "PySapien/My Apps/Alarmi/bitmap/box.bmp"
    alarmi_selectedbox = "PySapien/My Apps/Alarmi/bitmap/selectedbox.bmp"
    image = Image.new("1", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, WIDTH, HEIGHT), outline=0, fill=0)
    font = ImageFont.load_default()
    #add bg
    entertime_image = Image.open(alarmi_entertime).convert("1")
    image.paste(entertime_image, (0, 0))
    #add boxes
    box_image = Image.open(alarmi_box).convert("1")
    selectedbox_image = Image.open(alarmi_selectedbox).convert("1")
    image.paste(box_image, (16, 15))
    image.paste(box_image, (33, 15))
    image.paste(box_image, (59, 15))
    image.paste(box_image, (76, 15))
    #add selected option
    if selected == 0:
        image.paste(selectedbox_image, (16, 15))
    if selected == 1:
        image.paste(selectedbox_image, (33, 15))
    if selected == 2:
        image.paste(selectedbox_image, (59, 15))
    if selected == 3:
        image.paste(selectedbox_image, (76, 15))
    #add am/pm
    am_image = Image.open(alarmi_am).convert("1")
    pm_image = Image.open(alarmi_pm).convert("1")
    if ampm == "AM":
        image.paste(am_image, (100, 24))
    if ampm == "PM":
        image.paste(pm_image, (100, 24))
    #add digits
    digit_images = {
        0: Image.open(alarmi_inner0).convert("1"),
        1: Image.open(alarmi_inner1).convert("1"),
        2: Image.open(alarmi_inner2).convert("1"),
        3: Image.open(alarmi_inner3).convert("1"),
        4: Image.open(alarmi_inner4).convert("1"),
        5: Image.open(alarmi_inner5).convert("1"),
        6: Image.open(alarmi_inner6).convert("1"),
        7: Image.open(alarmi_inner7).convert("1"),
        8: Image.open(alarmi_inner8).convert("1"),
        9: Image.open(alarmi_inner9).convert("1")
    }
    image.paste(digit_images[digit1], (17, 22))
    image.paste(digit_images[digit2], (34, 22))
    image.paste(digit_images[digit3], (60, 22))
    image.paste(digit_images[digit4], (77, 22))
    #add banner
    draw.text((0, 0), toptext, font=font, fill=255)
    #draw framebuffer on screen
    oled.image(image)
    oled.show()

def select_time(bannertxt):
    alarmi_up = "PySapien/My Apps/Alarmi/sounds/up.mp3"
    alarmi_ping = "PySapien/My Apps/Alarmi/sounds/ping.mp3"
    alarmi_down = "PySapien/My Apps/Alarmi/sounds/down.mp3"
    global draw_select_time
    alarmi_action = "none"
    selected_box = 0
    ampm = "PM"
    digit1 = 1
    digit2 = 2
    digit3 = 0
    digit4 = 0
    holder = 0
    entering = True
    while entering == True:
        alarmi_action = "none"
        if pin1:
            play(alarmi_up)
            while pin1:
                time.sleep(0.1)
            alarmi_action = "right"
        if pin8:
            play(alarmi_down)
            while pin8:
                time.sleep(0.1)
            alarmi_action = "left"
        if pin3:
            play(alarmi_ping)
            while pin3:
                alarmi_action = "rightchoice"
                time.sleep(0.1)
                holder += 1
                if holder == 17:
                    play(alarmi_ping)
                if holder > 17:
                    alarmi_action = "rightchoice-hold"
            holder = 0
        if pin6:
            play(alarmi_ping)
            while pin6:
                alarmi_action = "leftchoice"
                time.sleep(0.1)
                holder += 1
                if holder == 17:
                    play(alarmi_ping)
                if holder > 17:
                    alarmi_action = "leftchoice-hold"
            holder = 0
        if alarmi_action == "rightchoice":
            selected_box += 1
            if selected_box > 4:
                selected_box = 0
        if alarmi_action == "leftchoice":
            selected_box -= 1
            if selected_box < 0:
                selected_box = 4
        if alarmi_action == "right":
            if selected_box == 0:
                digit1 += 1
                if digit1 > 1:
                    digit1 = 0
            if selected_box == 1:
                digit2 += 1
                if digit1 == 1:
                    if digit2 > 2:
                        digit2 = 0
                else:
                    if digit2 > 9:
                        digit2 = 0
            if selected_box == 2:
                digit3 += 1
                if digit3 > 5:
                    digit3 = 0
            if selected_box == 3:
                digit4 += 1
                if digit4 > 9:
                    digit4 = 0
            if selected_box == 4:
                if ampm == "AM":
                    ampm = "PM"
                else:
                    ampm = "AM"
        if alarmi_action == "left":
            if selected_box == 0:
                digit1 -= 1
                if digit1 < 0:
                    digit1 = 1
            if selected_box == 1:
                digit2 -= 1
                if digit2 < 0:
                    if digit1 == 1:
                        digit2 = 2
                    else:
                        digit2 = 9
            if selected_box == 2:
                digit3 -= 1
                if digit3 < 0:
                    digit3 = 5
            if selected_box == 3:
                digit4 -= 1
                if digit4 < 0:
                    digit4 = 9
            if selected_box == 4:
                if ampm == "AM":
                    ampm = "PM"
                else:
                    ampm = "AM"
        if digit1 == 1:
            if digit2 > 2:
                digit2 = 2
        if alarmi_action == "rightchoice-hold":
            entering = False
            return f"{digit1}{digit2}:{digit3}{digit4} {ampm}"
        alarmi_action = "none"
        draw_select_time(oled,selected_box,digit1,digit2,digit3,digit4,ampm,bannertxt)
        time.sleep(0.1)
    oled.show()


#main app code
def alarmi_system(stop_event, is_focused, set_focus, name):
    global select_time, robot_state
    sound_file = "PySapien/My Apps/Alarmi/My Alarms/alarm1.mp3"
    alarmi_ping = "PySapien/My Apps/Alarmi/sounds/ping.mp3"
    alarmi_whup = "PySapien/My Apps/Alarmi/sounds/whup.mp3"

    set_focus(True)
    robot_state = "focused"
    # Display current time
    now = datetime.datetime.now()
    play(alarmi_ping)
    display_diag(oled, f"time: {now.strftime('%I:%M %p')}")
    time.sleep(5)

    # Ask user to set system clock
    play(alarmi_whup)
    user_input = select_time("set system clock.")
    try:
        clock_dt = datetime.datetime.strptime(user_input, "%I:%M %p")
        formatted_time = clock_dt.strftime("%H:%M:%S")
        os.system(f"sudo date +%T -s '{formatted_time}'")
    except ValueError:
        print("Invalid clock format. Use hh:mm AM/PM (e.g., 07:30 AM)")
        return

    time.sleep(0.3)
    now = datetime.datetime.now()
    play(alarmi_ping)
    display_diag(oled, f"time set: {now.strftime('%I:%M %p')}")
    time.sleep(5)

    # Ask user to set alarm time
    play(alarmi_whup)
    alarm_time_str = select_time("set an alarm.")
    play(alarmi_ping)
    display_diag(oled, f"alarm: {alarm_time_str}")
    time.sleep(5)

    try:
        alarm_time = datetime.datetime.strptime(alarm_time_str, "%I:%M %p").time()
    except ValueError:
        print("Invalid alarm format. Use hh:mm AM/PM (e.g., 07:30 AM)")
        return

    play(alarmi_ping)
    print(f"Alarm set for {alarm_time_str}. Waiting...")
    display_diag(oled, "use tasker for clock mode.")
    time.sleep(5)
    set_focus(False)
    robot_state = "menu"
    alarm_triggered = False
    alarm_dismissed = False
    last_trigger_minute = None

    while not stop_event.is_set():
        now = datetime.datetime.now()
        now_time = now.time()

        # Reset dismiss flag if minute has changed
        if last_trigger_minute != now.minute:
            alarm_triggered = False
            alarm_dismissed = False

        if (now_time.hour == alarm_time.hour and now_time.minute == alarm_time.minute):
            if not alarm_triggered and not alarm_dismissed:
                play_loop(sound_file)
                set_focus(True)
                robot_state = "focused"
                alarm_triggered = True
                last_trigger_minute = now.minute
        else:
            alarm_triggered = False
            alarm_dismissed = False

        if is_focused():
            if alarm_triggered and not alarm_dismissed:
                display_diag(oled, "Alarm!!!")
                if pin6:
                    while pin6:
                        time.sleep(0.1)
                    play(menu_done)
                    alarm_dismissed = True
                    set_focus(False)
                    robot_stste = "idle"
            else:
                display_diag(oled, f"time: {now.strftime('%I:%M %p')}")
                time.sleep(3)
                display_diag(oled, f"alarm: {alarm_time_str}")
                time.sleep(3)

            if pin6:
                while pin6:
                    time.sleep(0.1)
                play(menu_done)
                set_focus(False)
                robot_stste = "idle"
        else:
            time.sleep(1)

# This must stay as a part of your app. the SMT system must be called to keep track of your app and launch it.
# The first string here MUST match the name of your app's folder.
manager.add_thread("Alarmi", alarmi_system)