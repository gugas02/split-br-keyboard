import board

from kmk.bootcfg import bootcfg

bootcfg(
    sense=board.GP15,
    storage=False,
    midi=False,
    mouse=False,
    usb_id={'manufacturer': 'Custom Keyboards', 'product': 'KeybPi 48 Keys'}
)