print("Starting")

import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.scanners.keypad import KeysScanner
from kmk.modules.split import Split, SplitSide, SplitType
from kmk.modules.macros import Macros, Press, Release, Tap, Delay
from kmk.extensions.international import International


keyboard = KMKKeyboard()

split = Split(
    split_flip=False,  # If both halves are the same, but flipped, set this True
    split_side=None,  # Sets if this is to SplitSide.LEFT or SplitSide.RIGHT, or use EE hands
    split_type=SplitType.UART,  # Defaults to UART
    split_target_left=True,  # Assumes that left will be the one on USB. Set to False if it will be the right
    uart_interval=20,  # Sets the uarts delay. Lower numbers draw more power
    data_pin=board.GP0,  # The primary data pin to talk to the secondary device with
    data_pin2=board.GP1,  # Second uart pin to allow 2 way communication
    uart_flip=True,  # Reverses the RX and TX pins if both are provided
    use_pio=True,  # Use RP2040 PIO implementation of UART. Required if you want to use other pins than RX/TX
)
keyboard.modules.append(split)
keyboard.modules.append(Macros())
keyboard.extensions.append(International())

keyboard.matrix = KeysScanner(
    pins=(
        board.GP15,board.GP9,board.GP27,board.GP22,board.GP16,                                           board.GP15,board.GP9,board.GP27,board.GP22,board.GP16,  
        board.GP14,board.GP8,board.GP28,board.GP26,board.GP17,                                           board.GP14,board.GP8,board.GP28,board.GP26,board.GP17,        
        board.GP13,board.GP10,board.GP29,board.GP21,board.GP19,  board.GP18,            board.GP13,     board.GP12,board.GP10,board.GP29,board.GP21,board.GP18,  
        board.GP12,board.GP11,board.GP23,board.GP20,          board.GP4,board.GP5,  board.GP7,board.GP6,           board.GP11,board.GP23,board.GP20,board.GP19,          
                                                              board.GP6,board.GP7,  board.GP5,board.GP4                                                                   
    ),
    value_when_pressed=False
)
WOW = KC.MACRO("keybpi")

keyboard.keymap = [
    [
        KC.QUOT,KC.MINS,KC.EQL,KC.LBRC,KC.COMM,                                          KC.DOT,KC.RBRC,KC.BSLASH,KC.RALT(KC.W),KC.ESC,
        KC.Q,KC.W,KC.E,KC.R,KC.T,                                                                             KC.Y,KC.U,KC.I,KC.O,KC.P,
        KC.A,KC.S,KC.D,KC.F,KC.G,                      KC.LSFT,        KC.SLSH,                            KC.H,KC.J,KC.K,KC.L,KC.SCLN,
        KC.Z,KC.X,KC.C,KC.V,                  KC.LCTRL,KC.TAB,         KC.LGUI,KC.GRAVE,                        KC.B,KC.N,KC.M,KC.MO(1),
                                              KC.LALT,KC.SPACE,        KC.BACKSPACE,KC.ENTER                                        
    ],
    [
        KC.N1,KC.N2,KC.N3,KC.N4,KC.N5,                                                                    KC.N6,KC.N7,KC.N8,KC.N9,KC.N0,
        KC.F1,KC.F2,KC.F3,KC.F4,KC.F5,                                                                    KC.NONUS_BSLASH,WOW,KC.NO,KC.NO,KC.NO,
        KC.F6,KC.F7,KC.F8,KC.F9,KC.F10,                KC.LSFT,        KC.KP_SLASH,                    KC.LEFT,KC.DOWN,KC.UP,KC.RIGHT,KC.F5,
        KC.F11,KC.F12,KC.NO,KC.NO,            KC.LCTRL,KC.PGUP,        KC.DEL,KC.INS,                        KC.NO,KC.NO,KC.MO(2),KC.NO,
                                               KC.LALT,KC.PGDN,        KC.HOME,KC.END                      
    ]
]

if __name__ == '__main__':
    keyboard.go()