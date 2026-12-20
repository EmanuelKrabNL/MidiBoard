# Based on Kai Pereira's MIDI-Keypad project. Thanks Kai!
import random
import time

import adafruit_midi
import analogio
import keypad
import neopixel
import rotaryio
import touchio
import usb_hid
import usb_midi
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode
from adafruit_midi.control_change import ControlChange
from adafruit_midi.note_off import NoteOff
from adafruit_midi.note_on import NoteOn
from microcontroller import pin


# Pin numbers follow the MidiBoard KiCad schematic.
TOUCH_PINS = (
    pin.GPIO1, pin.GPIO2, pin.GPIO3, pin.GPIO4,
    pin.GPIO5, pin.GPIO6, pin.GPIO7,
)
SWITCH_PINS = (pin.GPIO13, pin.GPIO43, pin.GPIO44)  # left, middle, right
SCALE = (60, 62, 64, 65, 67, 69, 71)  # C D E F G A B
PIXEL_COUNT = 3

midi_out = next(port for port in usb_midi.ports if isinstance(port, usb_midi.PortOut))
midi = adafruit_midi.MIDI(midi_out=midi_out, out_channel=0)
media = ConsumerControl(usb_hid.devices)

touch_pads = tuple(touchio.TouchIn(gpio) for gpio in TOUCH_PINS)
switches = keypad.Keys(SWITCH_PINS, value_when_pressed=False, pull=True)
encoder = rotaryio.IncrementalEncoder(pin.GPIO8, pin.GPIO9)
sliders = (analogio.AnalogIn(pin.GPIO10), analogio.AnalogIn(pin.GPIO11))
pixels = neopixel.NeoPixel(pin.GPIO12, PIXEL_COUNT, brightness=0.15)

# CC7 is volume and CC1 is modulation. Use a little hysteresis to avoid jitter.
slider_values = [None, None]
octave = 0
active_notes = [None] * (len(SCALE) + 1)
previous_encoder = encoder.position
next_slider_sample = 0.0
last_color = None
octave_colors = ((32, 0, 48), (0, 16, 48), (0, 36, 16), (48, 24, 0), (48, 0, 0))


def update_note(key, pressed, base_note):
    note = active_notes[key]
    if pressed and note is None:
        note = base_note + 12 * octave
        # The random switch and a touch pad can share a pitch.
        if note not in active_notes:
            midi.send(NoteOn(note, 100))
        active_notes[key] = note
    elif not pressed and note is not None:
        active_notes[key] = None
        if note not in active_notes:
            midi.send(NoteOff(note, 0))


while True:
    for key, pad in enumerate(touch_pads):
        update_note(key, pad.value, SCALE[key])

    event = switches.events.get()
    while event is not None:
        if event.key_number == 1:
            update_note(len(SCALE), event.pressed, random.choice(SCALE) if event.pressed else 0)
        elif event.pressed:
            step = -1 if event.key_number == 0 else 1
            octave = max(-2, min(2, octave + step))
            print("Octaaf:", octave)
        event = switches.events.get()

    position = encoder.position
    if position != previous_encoder:
        direction = ConsumerControlCode.VOLUME_INCREMENT if position > previous_encoder else ConsumerControlCode.VOLUME_DECREMENT
        media.send(direction)
        previous_encoder += 1 if position > previous_encoder else -1

    now = time.monotonic()
    if now >= next_slider_sample:
        for index, (slider, control) in enumerate(zip(sliders, (7, 1))):
            value = slider.value * 127 // 65535
            previous = slider_values[index]
            if previous is None or abs(previous - value) >= 2 or (value in (0, 127) and value != previous):
                midi.send(ControlChange(control, value))
                slider_values[index] = value
        next_slider_sample = now + 0.025

    color = (48, 48, 48) if any(note is not None for note in active_notes) else octave_colors[octave + 2]
    if color != last_color:
        pixels.fill(color)
        last_color = color
    time.sleep(0.005)
