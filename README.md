# MIDIBOARD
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
Ive also added lights cause why not!


<img width="780" height="781" alt="PCBfullMidiboard" src="https://github.com/user-attachments/assets/58c155f2-f3ca-4112-a641-4f0e96289148" />
<img width="1377" height="768" alt="SchematicsMidiboard" src="https://github.com/user-attachments/assets/9d1ade43-c5cc-4bfa-b06e-8998b87861ad" />
<img width="1130" height="670" alt="image" src="https://github.com/user-attachments/assets/2a0da664-1e10-4d49-9f66-0e3644ad7894" />
<img width="787" height="677" alt="image" src="https://github.com/user-attachments/assets/845ce102-3e3c-471e-8651-b4e14ba0e8c9" />





## Why have i made this?
For my lil sis, *duhhh...*

## What is its purpose?
***insert musical sounds and off key piano notes being played by a grizzly bear***



## Bill of materials

| Part | Quantity | Unit price (USD) | Supplier |
| --- | ---: | ---: | --- |
| Bourns PTA1543-2010CIB103 slide potentiometer | 2 | $1.84 | [Mouser](https://www.mouser.com/ProductDetail/Bourns/PTA1543-2010CIB103?qs=9fn1gpisni6bThVuvBFkDQ%3D%3D) |
| Rotary Encoder EC11 20mm with push button | 1 | $0.82 | [Tinytronics](https://www.tinytronics.nl/nl/schakelaars/manuele-schakelaars/rotary-encoders/rotary-encoder-ec11-20mm) |
| Adafruit 4960 SK6812MINI-E LEDs, pack of 10 | 1 | $2.95 | [DigiKey](https://www.digikey.com/en/products/detail/adafruit-industries-llc/4960/14302512) |
| Behogan ESP32-S3 Zero-compatible boards, pack of 2 | 1 | $13.41 | [Amazon.nl](https://www.amazon.nl/dp/B0FN3T15B3) |
| MidiBoard bare PCB fabrication, pack of 5 | 1 | $3.98 | [JLCPCB order](https://jlcpcb.com/user-center/orderDetails/?batchNum=W2026112307093001&type=myOrdersBatchSecendLevelRecordNoPay&batchOrderStatus=fileReview&batchBookingStatus=0&orderType=order_pcb,order_tdp) |
| Kailh Choc low-profile switches | 3 | $2.52 | [AliExpress](https://www.aliexpress.com/item/1005008883418065.html) |
| MBK 1u Choc V1 keycap | 3 | $0.38 | [Keebio](https://keeb.io/products/mbk-keycaps?variant=40261007147102) |

**Parts total: $33.54. The EC11 encoder cost €0.75; fit and pinout need verification. The ESP32 pack cost €12.26; pinout and footprint compatibility still need confirmation. The PCB price is €3.64 converted to approximately $3.98 on 29 November 2026.** The capacitive touch electrodes are part of the fabricated PCB. Shipping and taxes are still to be confirmed. See [BOM.csv](BOM.csv) for the Half Life export.
