import board
import busio
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.extensions.media_keys import MediaKeys
from kmk.modules.encoder import EncoderHandler
from kmk.modules.mouse_keys import MouseKeys
from kmk.extensions.lock_status import LockStatus
from kmk.extensions.display import Display, TextEntry
from kmk.extensions.display.ssd1306 import SSD1306




i2c = busio.I2C(board.GP5, board.GP4)
driver = SSD1306(i2c=i2c, device_address=0x3C)





keyboard = KMKKeyboard()
keyboard.modules.append(Layers())
keyboard.extensions.append(MediaKeys())
encoder_handler = EncoderHandler()
mouse_keys = MouseKeys()
keyboard.modules.append(encoder_handler)
keyboard.modules.append(mouse_keys)


title = TextEntry(text="KeenPadV2", x=0,y=0)
caps = TextEntry(text="Caps off", x=0,y=16)
display=Display(display=driver, entries=[title, caps], width=128, height= 32)
keyboard.extensions.append(display)

class CapsOLED(LockStatus):
    def after_hid_send(self, sandbox):
        super().after_hid_send(sandbox)
        if self.report_updated:
            caps.text="Caps on" if self.get_caps_lock() else "Caps off"
            display.render(keyboard.active_layers[0])

keyboard.extensions.append(CapsOLED())

keyboard.row_pins = (board.GP6, board.GP7, board.GP8, board.GP9, board.GP10, board.GP11, board.GP12)
keyboard.col_pins = (board.GP13, board.GP14, board.GP15, board.GP16, board.GP17, board.GP18, board.GP19, board.GP20, board.GP21, board.GP22, board.GP26, board.GP27, board.GP28)
keyboard.diode_orientation = DiodeOrientation.COL2ROW
keyboard.keymap = [
    [
        KC.ESC, KC.F1, KC.F2, KC.F3, KC.F4, KC.F5, KC.F6, KC.F7, KC.F8, KC.F9, KC.F10, KC.F11, KC.F12, 
        KC.GRV, KC.N1, KC.N2, KC.N3, KC.N4, KC.N5, KC.N6, KC.N7, KC.N8, KC.N9, KC.N0, KC.MINS, KC.EQL, 
        KC.TAB, KC.Q, KC.W, KC.E, KC.R, KC.T, KC.Y, KC.U, KC.I, KC.O, KC.P, KC.LBRC, KC.RBRC,
        KC.CAPS, KC.A, KC.S, KC.D, KC.F, KC.G, KC.H, KC.J, KC.K, KC.L, KC.SCLN, KC.QUOT, KC.ENT,
        KC.LSFT, KC.Z, KC.X, KC.C, KC.V, KC.B, KC.N, KC.M, KC.COMMA, KC.DOT, KC.SLSH, KC.RSFT, KC.UP,
        KC.MO(1), KC.LCTL, KC.LALT, KC.LCMD, KC.SPC, KC.RCMD, KC.RALT, KC.LEFT, KC.DOWN, KC.RIGHT, KC.NO, KC.NO, KC.NO,
        KC.F13, KC.F14, KC.F15, KC.F16, KC.F17, KC.DEL, KC.PGUP, KC.PGDOWN, KC.END, KC.BSPC, KC.BSLS, KC.MUTE, KC.MPLY
    ],
    [
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, 
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, 
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, 
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, 
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, 
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.NO, KC.NO, KC.NO, 
        KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, 
    ]
]



encoder_handler.pins = (
    (board.GP0, board.GP1, None), #page zoom
    (board.GP2, board.GP3, None) #volume
)

encoder_handler.map = [
    ((KC.LGUI(KC.MINS), KC.LGUI(KC.EQL)), (KC.VOLD, KC.VOLU)),
    ((KC.MW_DN, KC.MW_UP),(KC.MRWD, KC.MFFD))
]








if __name__ == "__main__":
    keyboard.go()