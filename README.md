# MIDIBOARD

![MidiBoard 3D render](Images/MidiBoard-render.png)

## What is this project?
Well, basically a simplified mini keyboard for my little sister.
Shes saying she wants to play piano, so i built her one! (Hopefully she wanted to play the piano because her cool brother also plays drums and piano, *rightttt..???*)
-# Im so funny i know right
Okay, back to the plot, i made this becuase she wants a piano (just to press some keys and never touch it again), so we are making here one! (we are so back)

## What does it do?
When you press the 'key looking things', while it is connected to a midi input supporting device, and the midi supporting device is actively running a midi supported application, and the firmware which makes the midi device input for the midi supporting device running the midi supported application is flashed, it should be ready to go! 
-# omg im so funny

## Why is this suited for my little sister?
I have put the letters of the notes on the midi device which is supported by the midi- okay ill stop... ;-; Okay, so, the letters give my little sister an indication of what note she is playing, and i have also decided to make a higher note actually higher! That way she knows how high or low a note will sound like without thinking!

## What can my midiboard do?
The left mechanical switch makes you go an octave lower, the right one makes you go an octave higher, and the middle one plays a random key!
The left slider 'does' the audio/volume, and the right one modulation!
I also added three little lights. Their color shows the octave and they light up white while I hold a note.







## Why have i made this?
For my lil sis, *duhhh...*

## What is its purpose?
***insert musical sounds and off key piano notes being played by a grizzly bear***

## How I use it

1. Plug the USB-C port into a computer with a USB data cable. Flash [CircuitPython for the Waveshare ESP32-S3-Zero](https://circuitpython.org/board/waveshare_esp32_s3_zero/).
2. From the [CircuitPython library bundle](https://circuitpython.org/libraries) for the installed version, copy `adafruit_midi`, `adafruit_hid`, `neopixel.mpy` and `adafruit_pixelbuf.mpy` (when included as a library) into `CIRCUITPY/lib`. Copy [boot.py](firmware/boot.py) and [code.py](firmware/code.py) to the root and reconnect USB with the pads untouched so touch can calibrate.
3. Pick the CircuitPython USB MIDI input in a DAW or software instrument. The seven copper pads play C through B. The Choc switches change octave down, play a random note, and change octave up. The left slider sends volume (CC7), the right one sends modulation (CC1), and the rotary dial sends host volume up/down. Its push contact is unwired.

| Control | ESP32-S3 pins |
| --- | --- |
| Touch pads C to B | GPIO1 to GPIO7 |
| Left, middle and right Choc switches | GPIO13, GPIO43 (TX), GPIO44 (RX) |
| Encoder A/B | GPIO8 / GPIO9 |
| Volume / modulation sliders | GPIO10 / GPIO11 |
| Three RGB LEDs | GPIO12 through U2 and R1 |

## PCB design and fabrication

![MidiBoard schematic with 5 V LED supply and data buffer](Images/MidiBoard-schematic.png)

- **The updated board** is the current KiCad design. The RGB LEDs run from USB 5 V. They have one 100 nF bypass capacitor each, and a 330 Ω DIN resistor after a 3.3 V-to-5 V buffer. The buffer has its own 100 nF capacitor. See the [schematic](Images/Midiboard.svg), [KiCad project](Production/Midiboard.kicad_pro), and [Updated Gerbers](Production/MidiBoard-gerbers.zip).
- **The original board** is the original board order and the [original Gerber package](Midiboard.zip). The original board connects the RGB LEDs to 3.3 V. Leave D1–D3 unpopulated if building a MIDI-only prototype on that PCB. The additional RGB parts in the list below are planned purchases. The [JLCPCB calculator](https://cart.jlcpcb.com/quote?orderType=1) showed €1.87 promotional / €3.75 standard fabrication for five 97 × 98 mm two-layer boards before Gerber review, tax and delivery.
- U1 was designed for the Waveshare ESP32-S3-Zero pinout. The Amazon pack is a Behogan version. Check the actual module pin labels and physical fit before soldering it.
- KiCad 10.0.4 reports zero electrical or design-rule violations on the updated board. I kept the original LED slots and used a 0.24 mm copper-to-edge rule for routed edges and slots. JLCPCB specifies a 0.20 mm fabrication minimum. The revised board and firmware still need a physical build test.

## Bill of materials

| Part | Quantity | Unit price (USD) | Supplier |
| --- | ---: | ---: | --- |
| Bourns PTA1543-2010CIB103 slide potentiometer | 2 | $1.84 | [Mouser](https://www.mouser.com/ProductDetail/Bourns/PTA1543-2010CIB103?qs=9fn1gpisni6bThVuvBFkDQ%3D%3D) |
| Rotary Encoder EC11 20mm with push button | 1 | $0.82 | [Tinytronics](https://www.tinytronics.nl/nl/schakelaars/manuele-schakelaars/rotary-encoders/rotary-encoder-ec11-20mm) |
| Adafruit 4960 SK6812MINI-E LEDs, pack of 10 | 1 | $2.95 | [DigiKey](https://www.digikey.com/en/products/detail/adafruit-industries-llc/4960/14302512) |
| Behogan ESP32-S3 Zero-compatible boards, pack of 2 | 1 | $13.41 | [Amazon.nl](https://www.amazon.nl/dp/B0FN3T15B3) |
| MidiBoard bare PCB fabrication, pack of 5 | 1 | $3.98 | [JLCPCB](https://jlcpcb.com/user-center/orderDetails/?batchNum=W2026112307093001&type=myOrdersBatchSecendLevelRecordNoPay&batchOrderStatus=fileReview&batchBookingStatus=0&orderType=order_pcb,order_tdp) |
| Kailh Choc low-profile switches | 3 | $2.52 | [AliExpress](https://www.aliexpress.com/item/1005008883418065.html) |
| MBK 1u Choc V1 keycap | 3 | $0.38 | [Keebio](https://keeb.io/products/mbk-keycaps?variant=40261007147102) |
| U2 TI SN74AHCT1G125DBVR 5 V logic buffer (SOT-23-5) | 1 | $0.16 | [DigiKey](https://www.digikey.nl/en/products/detail/texas-instruments/SN74AHCT1G125DBVR/376028) |
| R1 Yageo RC0805FR-07330RL 330 ohm 0805 resistor | 1 | $0.11 | [DigiKey](https://www.digikey.nl/en/products/detail/yageo/RC0805FR-07330RL/727866) |
| C1-C4 Samsung CL21B104KBCNNNC 100 nF 50 V X7R 0805 capacitors | 4 | $0.12 | [DigiKey](https://www.digikey.nl/en/products/detail/samsung-electro-mechanics/CL21B104KBCNNNC/3886661) |

**Parts total: $34.29 including the original PCB order and the planned RGB parts.** Fabrication of the updated board is a separate estimate. Shared shipping is pending. The touch electrodes are part of the PCB. See [BOM.csv](BOM.csv).
