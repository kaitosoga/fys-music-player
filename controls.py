from evdev import InputDevice, categorize, ecodes
import threading

DEVICE_PATH0 = "/dev/input/event3"
DEVICE_PATH1 = "/dev/input/event21"

def listen_for_media_keys():
    device = InputDevice(DEVICE_PATH0)
    
    print(f"Listening for media keys on {device.path}...")
    
    for event in device.read_loop():
        if event.type == ecodes.EV_KEY:
            key_event = categorize(event)
            
            if key_event.keystate == key_event.key_down:
                if key_event.keycode == "KEY_PLAYPAUSE":
                    print("Play/Pause")
                elif key_event.keycode == "KEY_NEXTSONG":
                    print("Next Track")
                elif key_event.keycode == "KEY_PREVIOUSSONG":
                    print("Previous Track")
                elif key_event.keycode == "KEY_VOLUMEUP":
                    print("Volume Up")
                elif key_event.keycode == "KEY_VOLUMEDOWN":
                    print("Volume Down")
                
                elif key_event.keycode == "KEY_F10":
                    print("F10 Pressed (Media Control Action for Play/Pause or similar)")
                elif key_event.keycode == "KEY_F11":
                    print("F11 Pressed (Media Control Action for Next Track or similar)")
                elif key_event.keycode == "KEY_F12":
                    print("F12 Pressed (Media Control Action for Previous Track or similar)")
                
                else:
                    print(f"Other Key: {key_event.keycode}")




def listen_for_media_keys_1():
    device = InputDevice(DEVICE_PATH1)
    
    print(f"Listening for media keys on {device.path}...")
    
    for event in device.read_loop():
        if event.type == ecodes.EV_KEY:
            key_event = categorize(event)
            
            if key_event.keystate == key_event.key_down:
                if key_event.keycode == "KEY_PAUSECD" or key_event.keycode == "KEY_PLAYCD":
                    print("Play/Pause")
                elif key_event.keycode == "KEY_NEXTSONG":
                    print("Next Track")
                elif key_event.keycode == "KEY_PREVIOUSSONG":
                    print("Previous Track")
                elif key_event.keycode == "KEY_VOLUMEUP":
                    print("Volume Up")
                elif key_event.keycode == "KEY_VOLUMEDOWN":
                    print("Volume Down")
                else:
                    print(f"Other Key: {key_event.keycode}")



thread1 = threading.Thread(target=listen_for_media_keys)
thread2 = threading.Thread(target=listen_for_media_keys_1)

thread1.start()
thread2.start()
