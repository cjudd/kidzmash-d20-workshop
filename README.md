# Roll for Initiative: Build Your Own Digital D20

KidzMash 2027 workshop · Friday, Jan 15 2027 · Christopher Judd

Build an electronic dice bag (D2 to D20) with an ESP8266, a tiny OLED screen, two
buttons and two LEDs. You take the kit home, so keep building!

**Workshop web page:** the same guides as nicely formatted pages live in [`docs/`](docs/index.md).

## The five projects

| # | Project | Sketch | You build |
|---|---------|--------|-----------|
| 1 | Blink | [`01_blink`](sketches/01_blink/01_blink.ino) | Flash the board's blue light |
| 2 | Button light | [`02_button_led`](sketches/02_button_led/02_button_led.ino) | Hold ROLL, the white LED lights |
| 3 | Hello KidzMash | [`03_hello_kidzmash`](sketches/03_hello_kidzmash/03_hello_kidzmash.ino) | Find the screen, say hello on it |
| 4 | Roll a D20 | [`04_roll_d20`](sketches/04_roll_d20/04_roll_d20.ino) | ROLL shows 1 to 20, with critical-hit lights |
| 5 | Dice bag | [`05_dice_bag`](sketches/05_dice_bag/05_dice_bag.ino) | A dragon intro, then pick D2 to D20 and roll |

Stuck on a project? Open the next project's sketch and keep going: each one works on its own.

## Guides

- [Set up your laptop](docs/setup.md) (at the workshop or at home)
- [Wiring diagrams](docs/wiring.md)
- [Level up and boss level challenges, plus take-home quests](docs/projects.md)
- [Troubleshooting checklist](docs/troubleshooting.md)
- [Parent co-pilot card](docs/copilot-card.html) (printable)
- [Hardware checklist](docs/hardware-checklist.md) (for organizers and for checking your kit)

## What's in the kit

ESP8266 NodeMCU board (30 pins) · 0.91" OLED screen (SSD1306, 128×32) · 2 push buttons ·
white LED · blue LED · half-size breadboard · jumper wires · micro-USB cable.

## Folder map

```
sketches/      Arduino IDE sketches, one folder per project (open the .ino)
pio_src/       PlatformIO wrappers that build the same sketches
platformio.ini PlatformIO project, one environment per sketch
docs/          Guides and the workshop web page
tools/         Script that draws the wiring diagrams
```

## For teens and grown-ups: PlatformIO

The same sketches build in VS Code with PlatformIO. Each project is an environment:

```sh
pio run -e 04_roll_d20               # build Project 4
pio run -e 04_roll_d20 -t upload     # build and upload
pio device monitor                   # Serial Monitor at 115200 baud
pio run                              # build all five
```

`platformio.ini` uses the official `espressif8266` platform with `board = nodemcuv2`, the same
board as **NodeMCU 1.0 (ESP-12E Module)** in the Arduino IDE.

