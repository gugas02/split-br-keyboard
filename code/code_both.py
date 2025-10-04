print("Starting")

import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.scanners.keypad import KeysScanner
from kmk.modules.split import Split, SplitSide, SplitType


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

keyboard.keymap = [
    [
        KC.QUOT,KC.MINS,KC.EQL,KC.LBRC,KC.COMM,                                         KC.DOT,KC.RBRC,KC.SLSH,KC.BSLASH,KC.ESC,
        KC.Q,KC.W,KC.E,KC.R,KC.T,                                                                       KC.Y,KC.U,KC.I,KC.O,KC.P,
        KC.A,KC.S,KC.D,KC.F,KC.G,                      KC.LSFT, KC.LCTRL,                            KC.H,KC.J,KC.K,KC.L,KC.SCLN,
        KC.Z,KC.X,KC.C,KC.V,                  KC.SCOLON,KC.TAB, KC.BACKSPACE,KC.ENTER,                   KC.B,KC.N,KC.M,KC.MO(2),
                                              KC.SPACE,KC.LALT, KC.HOME,KC.END                      
    ],
    [
        KC.N1,KC.N2,KC.N3,KC.N4,KC.N5,                                                             KC.N6,KC.N7,KC.N8,KC.N9,KC.N0,
        KC.NO,KC.UP,KC.NO,KC.NO,KC.NO,                                                             KC.F1,KC.F2,KC.F3,KC.F4,KC.F5,
        KC.LEFT,KC.DOWN,KC.RIGHT,KC.NO,KC.NO,          KC.LSFT, KC.LCTRL,                         KC.F6,KC.F7,KC.F8,KC.F9,KC.F10,
        KC.NO,KC.NO,KC.NO,KC.NO,               KC.PGUP,KC.LALT, KC.DEL,KC.INS,                         KC.F11,KC.F12,KC.NO,KC.NO,
                                               KC.PGDN,KC.PSCR, KC.HOME,KC.END                      
    ]
]

if __name__ == '__main__':
    keyboard.go()