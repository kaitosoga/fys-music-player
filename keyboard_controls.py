import evdev
from evdev import InputDevice, categorize, ecodes

DEVICE_PATH = "/dev/input/event3"

def listen_for_media_keys():
    device = InputDevice(DEVICE_PATH)
    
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

if __name__ == "__main__":
    listen_for_media_keys()
