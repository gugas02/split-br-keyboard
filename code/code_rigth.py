print("Starting")

import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner
from kmk.modules.split import Split, SplitSide, SplitType
from kmk.modules.layers import Layers

keyboard = KMKKeyboard()

keyboard.modules.append(Layers())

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

keyboard.coord_mapping = [
     0,  1,  2,  3,  4,         24, 25, 26, 27, 28,  
     5,  6,  7,  8,  9,         29, 30, 31, 32, 33,  
    10, 11, 12, 13, 14, 15, 34, 35, 36, 37, 38, 39,
    16, 17, 18, 19, 20, 21, 40, 41, 42, 43, 44, 45, 
                    22, 23, 46, 47
]

keyboard.matrix = KeysScanner(
    pins=(
                            board.GP15,board.GP9,board.GP27,board.GP22,board.GP16,  
                            board.GP14,board.GP8,board.GP28,board.GP26,board.GP17,        
            board.GP13,     board.GP12,board.GP10,board.GP29,board.GP21,board.GP18,  
        board.GP7,board.GP6,        board.GP11,board.GP23,board.GP20,board.GP19,          
        board.GP5,board.GP4                                                                   
    ),
    value_when_pressed=False
)


keyboard.keymap = [
    [
        KC.QUOT,KC.MINS,KC.EQL,KC.LBRC,KC.COMM,                                          KC.DOT,KC.RBRC,KC.BSLASH,KC.RALT(KC.W),KC.ESC,
        KC.Q,KC.W,KC.E,KC.R,KC.T,                                                                             KC.Y,KC.U,KC.I,KC.O,KC.P,
        KC.A,KC.S,KC.D,KC.F,KC.G,                      KC.LSFT,        KC.SLSH,                            KC.H,KC.J,KC.K,KC.L,KC.SCLN,
        KC.Z,KC.X,KC.C,KC.V,                  KC.LCTRL,KC.TAB,         KC.HOME,KC.END,                         KC.B,KC.N,KC.M,KC.MO(1),
                                              KC.LALT,KC.SPACE,        KC.BACKSPACE,KC.ENTER                                        
    ],
    [
        KC.N1,KC.N2,KC.N3,KC.N4,KC.N5,                                                                    KC.N6,KC.N7,KC.N8,KC.N9,KC.N0,
        KC.F1,KC.F2,KC.F3,KC.F4,KC.F5,                                                                    KC.NO,KC.NO,KC.NO,KC.NO,KC.NO,
        KC.F6,KC.F7,KC.F8,KC.F9,KC.F10,                KC.LSFT,        KC.PSCR,                    KC.LEFT,KC.DOWN,KC.UP,KC.RIGHT,KC.F5,
        KC.F11,KC.F12,KC.NO,KC.NO,            KC.LCTRL,KC.PGUP,        KC.DEL,KC.INS,                        KC.NO,KC.NO,KC.MO(2),KC.NO,
                                               KC.LALT,KC.PGDN,        KC.HOME,KC.END                      
    ],
    [
        KC.MINUS,KC.EQUAL,KC.LBRACKET,KC.RBRACKET,KC.BSLASH,                                                                                            KC.SCOLON,KC.QUOTE,KC.GRAVE,KC.COMMA,KC.DOT,
        KC.SLASH,KC.KP_SLASH,KC.KP_ASTERISK,KC.KP_MINUS,KC.KP_PLUS,                                                                    KC.KP_DOT,KC.KP_EQUAL,KC.KP_COMMA,KC.KP_EQUAL_AS400,KC.TILDE,
        KC.EXCLAIM,KC.AT,KC.HASH,KC.DOLLAR,KC.PERCENT,                                      KC.CIRCUMFLEX,   KC.AMPERSAND,           KC.ASTERISK,KC.LEFT_PAREN,KC.RIGHT_PAREN,KC.UNDERSCORE,KC.PLUS,
        KC.LEFT_CURLY_BRACE,KC.RIGHT_CURLY_BRACE,KC.PIPE,KC.COLON,  KC.DOUBLE_QUOTE,KC.LEFT_ANGLE_BRACKET,   KC.RIGHT_ANGLE_BRACKET,KC.QUESTION,                            KC.NO,KC.NO,KC.NO,KC.NO,
                                                                              KC.RGUI(KC.E),KC.RGUI(KC.R),   KC.RGUI(KC.LSFT(KC.S)),KC.RGUI(KC.L)                                        
    ]
]
if __name__ == '__main__':
    keyboard.go()