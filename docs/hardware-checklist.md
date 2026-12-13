# Hardware checklist

## Your kit (check it at the start)

- [ ] ESP8266 NodeMCU board (30 pins)
- [ ] 0.91" OLED screen (4 pins: GND, VCC, SCL, SDA)
- [ ] 2 push buttons
- [ ] 1 white LED and 1 blue LED
- [ ] Half-size breadboard (400 holes)
- [ ] Jumper wires (at least 12)
- [ ] Micro-USB cable

Missing something? Raise your hand before you start.

## Organizer checklist

### Two weeks before

- [ ] Test-fit one board on the half-size breadboard: both pin rows must have at
      least one free hole beside them. If not, plan to straddle two breadboards or
      wire the board's pins from underneath.
- [ ] Test one kit cable for data (Blink uploads), not just charging.
- [ ] Run all five sketches on one fully wired kit, start to finish.
- [ ] Confirm with KidzMash: an "install the Arduino IDE at home first if you can" note
      in the pre-event email, with the [setup guide](setup.md) and the Windows
      [CH343SER driver](https://www.wch-ic.com/downloads/CH343SER_EXE.html) link.
- [ ] Print 20 [parent co-pilot cards](copilot-card.html) (double-sided).

### Packing list

- [ ] 20 kits, each checked against the list above
- [ ] Spares: 2 boards, 2 screens, 6 buttons, 4 white and 4 blue LEDs, a bag of jumpers, 2 cables
- [ ] 4 to 5 USB-C to USB-A adapters
- [ ] 2 loaner laptops with the Arduino IDE, the esp8266 board package and both libraries already installed
- [ ] A USB stick with the Arduino IDE installers (Windows, macOS) and the handout repo ZIP,
      in case the Wi-Fi struggles
- [ ] Power strips and extension cords for 20 laptops
- [ ] A real d20 for the hook
- [ ] Presenter laptop with the deck and a fully built dice bag for the demo

### On the day, before doors

- [ ] Venue Wi-Fi works; the network name and password are on the screen and tables
- [ ] Handout QR code on the screen
- [ ] One co-pilot card and one kit per seat
- [ ] Demo dice bag powered and showing the dragon intro

## Pin map (finished build)

| Board label | GPIO | Part | Mode |
|------|------|------|------|
| D4 | 2 | On-board blue LED (Project 1; LOW = on) | OUTPUT |
| D5 | 14 | ROLL button → GND | INPUT_PULLUP (pressed = LOW) |
| D6 | 12 | DIE-TYPE button → GND | INPUT_PULLUP (pressed = LOW) |
| D2 | 4 | OLED SDA | I2C |
| D1 | 5 | OLED SCL | I2C |
| D7 | 13 | White LED (highest roll) | OUTPUT |
| D0 | 16 | Blue LED (a 1) | OUTPUT |
| 3V3 | | OLED VCC | power |
| GND | | GND rail | ground |

Serial Monitor speed: **115200** baud. Screen address: **0x3C**.
