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

## how do i actually use this thing?

The original firmware was based on [Kai Pereira’s MIDI-Keypad project](https://github.com/KaiPereira/MIDI-Keypad). Thanks Kai!

1. Grab a USB-C data cable and plug it into your computer. Flash [CircuitPython for the Waveshare ESP32-S3-Zero](https://circuitpython.org/board/waveshare_esp32_s3_zero/).
2. Open the [library bundle](https://circuitpython.org/libraries) for your CircuitPython version. Copy adafruit_midi, adafruit_hid, neopixel.mpy and adafruit_pixelbuf.mpy (if it's in the bundle) into CIRCUITPY/lib. Then put [boot.py](firmware/boot.py) and [code.py](firmware/code.py) straight onto the CIRCUITPY drive. Unplug it and plug it back in. Leave the pads alone for a sec while it figures out what no touch feels like lol.
3. Pick CircuitPython as the USB MIDI input in your music app and load an instrument. The copper pads go from C to B. The three clicky keys are octave down, random note and octave up. The left slider does volume (CC7), the right one does modulation (CC1), and the dial changes your computer's volume. The dial can click too, but i didnt wire up the click.

| Control | ESP32-S3 pins |
| --- | --- |
| Touch pads C to B | GPIO1 to GPIO7 |
| Left, middle and right Choc switches | GPIO13, GPIO43 (TX), GPIO44 (RX) |
| Encoder A/B | GPIO8 / GPIO9 |
| Volume / modulation sliders | GPIO10 / GPIO11 |
| Three RGB LEDs | GPIO12 through U2 and R1 |

## what i changed on the pcb

![MidiBoard schematic with 5 V LED supply and data buffer](Images/MidiBoard-schematic.png)

- The RGB leds now get 5 V from USB. Each led gets a 100 nF cap, and the 3.3 V data goes through a buffer and a 330 Ω resistor before it hits the first led. The buffer gets its own 100 nF cap too. I put the [schematic](Images/Midiboard.svg), [KiCad project](Production/Midiboard.kicad_pro) and [Gerbers](Production/MidiBoard-gerbers.zip) here.
- I already ordered the [original boards](Midiboard.zip). The leds get 3.3 V on those, so if i build one just for MIDI i can leave D1–D3 empty. I still need to buy the extra RGB parts. The [JLCPCB calculator](https://cart.jlcpcb.com/quote?orderType=1) showed €1.87 on sale or €3.75 normally for five 97 × 98 mm two-layer boards, before they check the Gerbers and add tax and shipping.
- I drew U1 for the Waveshare ESP32-S3-Zero. The one i got from Amazon is from Behogan, so im gonna check the pin labels and see if it fits before soldering it.
- KiCad 10.0.4 found zero electrical or design-rule errors. I kept the original led slots and used 0.24 mm copper clearance around the routed edges and slots. JLCPCB's minimum is 0.20 mm. I still have to try the updated board and firmware on real hardware.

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
