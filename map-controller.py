#!/usr/bin/python3
import subprocess
import time

import evdev

# ABS_Z = left trigger
# ABS_RZ = right trigger
# BTN_TL = left shoulder
# BTN_TR = right shoulder
# BTN_THUMBL = left thumbstick down
# BTN_THUMBR = right thumbstick down
# ('BTN_A', 'BTN_GAMEPAD', 'BTN_SOUTH') = a button
# ('BTN_B', 'BTN_EAST') = b button
# ('BTN_NORTH', 'BTN_X') = x button
# ('BTN_WEST', 'BTN_Y') = y button
# DPAD_UP = D up
# DPAD_DOWN = D down
# DPAD_LEFT = D left
# DPAD_RIGHT - D right
# BTN_SELECT = select button
# BTN_START = start button
# BTN_MODE = home button

# STICK_L_UP = left stick up
# STICK_L_DOWN = left stick down
# STICK_L_LEFT = left stick left
# STICK_L_RIGHT = left stick right

# STICK_R_UP = right stick up
# STICK_R_DOWN = right stick down
# STICK_R_LEFT = right stick left
# STICK_R_RIGHT = right stick right


CENTER_TOLERANCE = 3200
TRIGGER_TOLERANCE = 35
EVENT_COOLDOWN = 0.23


class BindEvent:
    def __init__(
        self,
        label,
        bind,
        command,
        layer="default",
        cooldown=EVENT_COOLDOWN,
        sharecd=None,
    ):
        self.bind = bind
        self.label = label
        self.command = command
        self.layer = layer
        self.cooldown = cooldown
        self.sharecd = sharecd

    def trigger(self):
        if self.sharecd != None:
            if checkDebounce(self.sharecd):
                updateDebounce(self.sharecd, self.cooldown)
                try:
                    subprocess.Popen(self.command, shell=True)
                except:
                    print(f"error executing the command {self.label}")

            else:
                print(f"{self.sharecd} is on cooldown")

        else:
            if checkDebounce(self.label):
                updateDebounce(self.label, self.cooldown)
                try:
                    subprocess.Popen(self.command, shell=True)
                except:
                    print(f"error executing the command {self.label}")

            else:
                print(f"{self.label} is on cooldown")


devices = [evdev.InputDevice(path) for path in evdev.list_devices()]


def listDevices():
    for device in devices:
        print(device.path, device.name, device.phys)


def checkDebounce(action):
    return cooldown.get(action, 0) - time.time() <= 0


def updateDebounce(action, cd):
    cooldown.update({action: time.time() + cd})


cooldown = {}
stickL_y_pos = "center"
stickL_x_pos = "center"
stickR_y_pos = "center"
stickR_x_pos = "center"

buttons_down = []

# select controller to be used
DEVICE_NAME = "Microsoft X-Box 360 pad"
devices = [evdev.InputDevice(name) for name in evdev.list_devices()]
for device in devices:
    if device.name == DEVICE_NAME:
        selected_device = device

current_layer = "default"
WINDOW_LAYER_BIND = ["BTN_START", "DPAD_DOWN"]

# binds here for now - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
binds = []

# move focus
SELECT_LEFT_WINDOW = BindEvent(
    "selectLeftWindow",
    ["STICK_L_LEFT"],
    "hyprctl dispatch 'hl.dsp.focus({ direction = \"l\" })'",
    "control",
    cooldown=0.2,
)
binds.append(SELECT_LEFT_WINDOW)

SELECT_LEFT_WINDOW = BindEvent(
    "selectLeftWindow",
    ["STICK_L_RIGHT"],
    "hyprctl dispatch 'hl.dsp.focus({ direction = \"r\" })'",
    "control",
    cooldown=0.2,
)
binds.append(SELECT_LEFT_WINDOW)

SELECT_DOWN_WINDOW = BindEvent(
    "selectLeftWindow",
    ["STICK_L_DOWN"],
    "hyprctl dispatch 'hl.dsp.focus({ direction = \"d\" })'",
    "control",
    cooldown=0.2,
)
binds.append(SELECT_DOWN_WINDOW)

SELECT_DOWN_WINDOW = BindEvent(
    "selectLeftWindow",
    ["STICK_L_UP"],
    "hyprctl dispatch 'hl.dsp.focus({ direction = \"u\" })'",
    "control",
    cooldown=0.2,
)
binds.append(SELECT_DOWN_WINDOW)

# move window
WINDOW_MOVE_COOLDOWN = 1
MOVE_WINDOW_LEFT = BindEvent(
    "moveWindowLeft",
    ["STICK_R_LEFT", "ABS_Z"],
    "hyprctl dispatch 'hl.dsp.window.move({direction = \"l\"})'",
    "control",
    cooldown=WINDOW_MOVE_COOLDOWN,
    sharecd="windowMove",
)
binds.append(MOVE_WINDOW_LEFT)

MOVE_WINDOW_RIGHT = BindEvent(
    "moveWindowRight",
    ["STICK_R_RIGHT", "ABS_Z"],
    "hyprctl dispatch 'hl.dsp.window.move({direction = \"r\"})'",
    "control",
    cooldown=WINDOW_MOVE_COOLDOWN,
    sharecd="windowMove",
)
binds.append(MOVE_WINDOW_RIGHT)

MOVE_WINDOW_UP = BindEvent(
    "moveWindowUp",
    ["STICK_R_UP", "ABS_Z"],
    "hyprctl dispatch 'hl.dsp.window.move({direction = \"u\"})'",
    "control",
    sharecd="windowMove",
)
binds.append(MOVE_WINDOW_UP)

MOVE_WINDOW_DOWN = BindEvent(
    "moveWindowDown",
    ["STICK_R_DOWN", "ABS_Z"],
    "hyprctl dispatch 'hl.dsp.window.move({direction = \"d\"})'",
    "control",
    cooldown=WINDOW_MOVE_COOLDOWN,
    sharecd="windowMove",
)
binds.append(MOVE_WINDOW_DOWN)

# switch workspace
WORKSPACE_RIGHT = BindEvent(
    "workspaceRight",
    ["BTN_TR"],
    "hyprctl dispatch 'hl.dsp.focus({ workspace = \"+1\" })'",
    "control",
)
binds.append(WORKSPACE_RIGHT)

WORKSPACE_LEFT = BindEvent(
    "workspaceLeft",
    ["BTN_TL"],
    "hyprctl dispatch 'hl.dsp.focus({ workspace = \"-1\" })'",
    "control",
)
binds.append(WORKSPACE_LEFT)

# move to worspace
MOVE_WORKSPACE_RIGHT = BindEvent(
    "moveWorkspaceRight",
    ["DPAD_RIGHT"],
    "hyprctl dispatch 'hl.dsp.window.move({workspace = \"+1\"})'",
    "control",
)
binds.append(MOVE_WORKSPACE_RIGHT)

MOVE_WORKSPACE_LEFT = BindEvent(
    "moveWorkspaceLeft",
    ["DPAD_LEFT"],
    "hyprctl dispatch 'hl.dsp.window.move({workspace = \"-1\"})'",
    "control",
)
binds.append(MOVE_WORKSPACE_LEFT)

# overlays
SteamToggle = BindEvent(
    "steamToggle",
    ["BTN_MODE"],
    "hyprctl dispatch 'hl.dsp.focus({ workspace = \"special:gameOverlay\" })'",
    "control",
)
binds.append(SteamToggle)

chatToggle = BindEvent(
    "chatToggle",
    ["BTN_THUMBR", "DPAD_LEFT"],
    "hyprctl dispatch 'hl.dsp.focus({ workspace = \"special:communication\" })'",
    "control",
)
binds.append(chatToggle)


kandoToggle = BindEvent(
    "kandoToggle",
    ["BTN_THUMBR", "BTN_THUMBL"],
    "kando -t con-menu",
    "all",
)
binds.append(kandoToggle)


# ------------------------------------------------------------------------------------

subprocess.Popen(
    'noctalia msg notification-show \'{"summary": "Gamepad Control Enabled", "icon": "device-gamepad-2" }\'',
    shell=True,
)
listDevices()
for event in selected_device.read_loop():
    if event.type == evdev.ecodes.EV_KEY:
        keyEv = evdev.events.KeyEvent(event)

        if keyEv.keystate == 1 and keyEv.keycode not in buttons_down:
            buttons_down.append(keyEv.keycode)

        elif keyEv.keystate == 0 and keyEv.keycode in buttons_down:
            buttons_down.remove(keyEv.keycode)

    # left stick x-axis
    elif event.type == evdev.ecodes.EV_ABS:
        print(event.value)
        abs_code = evdev.ecodes.ABS[event.code]
        if abs_code == "ABS_X":
            if -CENTER_TOLERANCE < event.value < CENTER_TOLERANCE:
                # center
                if "STICK_L_RIGHT" in buttons_down:
                    buttons_down.remove("STICK_L_RIGHT")
                if "STICK_L_LEFT" in buttons_down:
                    buttons_down.remove("STICK_L_LEFT")
            elif event.value > CENTER_TOLERANCE:
                # right
                if "STICK_L_RIGHT" not in buttons_down:
                    buttons_down.append("STICK_L_RIGHT")
                if "STICK_L_LEFT" in buttons_down:
                    buttons_down.remove("STICK_L_LEFT")
            elif event.value < -CENTER_TOLERANCE:
                # Left
                if "STICK_L_LEFT" not in buttons_down:
                    buttons_down.append("STICK_L_LEFT")
                if "STICK_L_RIGHT" in buttons_down:
                    buttons_down.remove("STICK_L_RIGHT")

        # left stick y-axis
        elif abs_code == "ABS_Y":
            if -CENTER_TOLERANCE < event.value < CENTER_TOLERANCE:
                # center
                if "STICK_L_UP" in buttons_down:
                    buttons_down.remove("STICK_L_UP")
                if "STICK_L_DOWN" in buttons_down:
                    buttons_down.remove("STICK_L_DOWN")
            elif event.value >= CENTER_TOLERANCE:
                # down
                if "STICK_L_DOWN" not in buttons_down:
                    buttons_down.append("STICK_L_DOWN")
                if "STICK_L_UP" in buttons_down:
                    buttons_down.remove("STICK_L_UP")
            elif event.value < -CENTER_TOLERANCE:
                # up
                if "STICK_L_UP" not in buttons_down:
                    buttons_down.append("STICK_L_UP")
                if "STICK_L_DOWN" in buttons_down:
                    buttons_down.remove("STICK_L_DOWN")

        # right stick x-axis
        if abs_code == "ABS_RX":
            if -CENTER_TOLERANCE < event.value < CENTER_TOLERANCE:
                # center
                if "STICK_R_LEFT" in buttons_down:
                    buttons_down.remove("STICK_R_LEFT")
                if "STICK_R_RIGHT" in buttons_down:
                    buttons_down.remove("STICK_R_RIGHT")
            elif event.value < -CENTER_TOLERANCE:
                # left
                if "STICK_R_LEFT" not in buttons_down:
                    buttons_down.append("STICK_R_LEFT")
                if "STICK_R_RIGHT" in buttons_down:
                    buttons_down.remove("STICK_R_RIGHT")
            elif event.value >= CENTER_TOLERANCE:
                if "STICK_R_RIGHT" not in buttons_down:
                    buttons_down.append("STICK_R_RIGHT")
                if "STICK_R_LEFT" in buttons_down:
                    buttons_down.remove("STICK_R_LEFT")

        # right stick y-axis
        elif abs_code == "ABS_RY":
            if -CENTER_TOLERANCE < event.value < CENTER_TOLERANCE:
                # center
                if "STICK_R_UP" in buttons_down:
                    buttons_down.remove("STICK_R_UP")
                if "STICK_R_DOWN" in buttons_down:
                    buttons_down.remove("STICK_R_DOWN")
            elif event.value >= CENTER_TOLERANCE:
                # down
                if "STICK_R_Down" not in buttons_down:
                    buttons_down.append("STICK_R_DOWN")
                if "STICK_R_UP" in buttons_down:
                    buttons_down.remove("STICK_R_UP")
            elif event.value < -CENTER_TOLERANCE:
                # up
                if "STICK_R_UP" not in buttons_down:
                    buttons_down.append("STICK_R_UP")
                if "STICK_R_DOWN" in buttons_down:
                    buttons_down.remove("STICK_R_DOWN")

        if abs_code == "ABS_RZ" or abs_code == "ABS_Z":
            if event.value >= TRIGGER_TOLERANCE:
                if abs_code not in buttons_down:
                    buttons_down.append(abs_code)
            elif event.value < TRIGGER_TOLERANCE:
                if abs_code in buttons_down:
                    buttons_down.remove(abs_code)

        if abs_code == "ABS_HAT0X":
            if event.value >= 1:
                if "DPAD_RIGHT" not in buttons_down:
                    buttons_down.append("DPAD_RIGHT")
                if "DPAD_LEFT" in buttons_down:
                    buttons_down.remove("DPAD_LEFT")
            elif event.value <= -1:
                if "DPAD_LEFT" not in buttons_down:
                    buttons_down.append("DPAD_LEFT")
                if "DPAD_RIGHT" in buttons_down:
                    buttons_down.remove("DPAD_RIGHT")
            elif event.value == 00:
                if "DPAD_LEFT" in buttons_down:
                    buttons_down.remove("DPAD_LEFT")
                if "DPAD_RIGHT" in buttons_down:
                    buttons_down.remove("DPAD_RIGHT")

        if abs_code == "ABS_HAT0Y":
            if event.value <= -1:
                if "DPAD_UP" not in buttons_down:
                    buttons_down.append("DPAD_UP")
                if "DPAD_DOWN" in buttons_down:
                    buttons_down.remove("DPAD_DOWN")
            elif event.value >= 1:
                if "DPAD_DOWN" not in buttons_down:
                    buttons_down.append("DPAD_DOWN")
                if "DPAD_UP" in buttons_down:
                    buttons_down.remove("DPAD_UP")
            elif event.value == 0:
                if "DPAD_DOWN" in buttons_down:
                    buttons_down.remove("DPAD_DOWN")
                if "DPAD_UP" in buttons_down:
                    buttons_down.remove("DPAD_UP")

    for binding in binds:
        if set(WINDOW_LAYER_BIND).issubset(buttons_down):
            if checkDebounce("switchMode"):
                if current_layer == "default":
                    current_layer = "control"
                    try:
                        subprocess.run(
                            'noctalia msg notification-show \'{"summary": "Gamepad layer: window control", "icon": "browser" }\'',
                            shell=True,
                        )
                    except:
                        print("error providing mode switch notification")
                elif current_layer == "control":
                    current_layer = "default"
                    try:
                        subprocess.run(
                            'noctalia msg notification-show \'{"summary": "Gamepad layer: default", "icon": "device-gamepad-2" }\'',
                            shell=True,
                        )
                    except:
                        print("error providing mode switch notification")
                updateDebounce("switchMode", 2.5)

        if set(binding.bind).issubset(buttons_down):
            if binding.layer == current_layer or binding.layer == "all":
                binding.trigger()
