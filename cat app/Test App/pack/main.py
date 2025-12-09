#This is an example of an app. It runs with the robot until it is killed.
#If it requires a new module, put it here. It must run as a definition.

def print_counter(stop_event, is_focused, set_focus, name):
    testnum = 0
    while not stop_event.is_set():
        testnum += 1
        print(testnum)
        time.sleep(1)
        if is_focused():
            display_diag(oled,str(testnum))
            if pin6:
                while pin6:
                    time.sleep(0.1)
                set_focus(False)
        

#This must stay as a part of your app. the SMT system must be called to keep track of your app and launch it. It WILL be a syntax error for now.
#The first string here  |||  MUST match the name of you app's folder. That's how the GUI operates and finds the banners.
manager.add_thread("Test App", print_counter)