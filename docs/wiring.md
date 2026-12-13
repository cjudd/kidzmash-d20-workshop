# Wiring diagrams

**Unplug the USB cable before you add or move any wire.** Plug it back in when
you're done and ready to upload.

Each project keeps the wires from the one before, so you only add a few each time.

## Breadboard basics

- Push the ESP32 into the middle of the breadboard so its two rows of pins sit on
  opposite sides of the center gap.
- The long line marked **blue (-)** along the edge is the **GND rail**. Every part's
  ground wire goes there, and one wire connects the rail to a **GND** pin on the board.
- Holes in the same short row of 5 are connected. Holes across the center gap are not.
- Read the pin names printed on **your** board. The diagram shows the board with the
  antenna at the top and the USB plug at the bottom.

## Project 1: Blink

No wiring. The blue light is already on the board (GPIO 2).

![The ESP32 board: the blue light is wired to GPIO 2](img/wiring-p1.svg)

## Project 2: Button light

| Part | Leg | Goes to |
|------|-----|---------|
| GND rail | | board **GND** |
| ROLL button | one leg | **GPIO 4** |
| ROLL button | other leg | GND rail |
| White LED | long leg (+) | **GPIO 25** |
| White LED | short leg (-) | GND rail |

![Project 2 wiring](img/wiring-p2.svg)

## Project 3: Hello KidzMash

Keep Project 2. Add the screen:

| OLED pin | Goes to |
|----------|---------|
| GND | GND rail |
| VCC | **3V3** (not 5V!) |
| SCL | **GPIO 22** |
| SDA | **GPIO 21** |

![Project 3 wiring](img/wiring-p3.svg)

## Project 4: Roll a D20

Keep Projects 2 and 3. Add the blue LED:

| Part | Leg | Goes to |
|------|-----|---------|
| Blue LED | long leg (+) | **GPIO 26** |
| Blue LED | short leg (-) | GND rail |

![Project 4 wiring](img/wiring-p4.svg)

## Project 5: Dice bag

Keep everything. Add the second button:

| Part | Leg | Goes to |
|------|-----|---------|
| DIE-TYPE button | one leg | **GPIO 18** |
| DIE-TYPE button | other leg | GND rail |

![Project 5 wiring](img/wiring-p5.svg)

## The finished dice bag: every wire

| From | To | What it does |
|------|----|--------------|
| board GND | GND rail | shared ground |
| GPIO 4 | ROLL button → GND rail | rolls the die |
| GPIO 18 | DIE-TYPE button → GND rail | picks the die |
| GPIO 25 | white LED long leg; short leg → GND rail | lights on the highest number |
| GPIO 26 | blue LED long leg; short leg → GND rail | lights on a 1 |
| 3V3 | OLED VCC | powers the screen |
| GPIO 21 | OLED SDA | screen data |
| GPIO 22 | OLED SCL | screen clock |
| GND rail | OLED GND | screen ground |

## Why no resistors on the LEDs?

Most LED projects need a resistor (220 to 330 Ω) to stop too much current flowing.
This board's pins give 3.3 volts, and white and blue LEDs need about 3 volts to light,
so only a small current flows. **This trick only works with white or blue LEDs on a
3.3 V board.** With red, yellow or green LEDs, or on a 5 V board like an Arduino Uno,
always use a resistor.

## Why these pins?

- Buttons stay off GPIO 0, 2, 5 and 12: the board checks those pins when it starts up.
- GPIO 34 to 39 can't use the built-in pull-up resistor that the buttons need.
- GPIO 21 and 22 are the ESP32's usual I2C pins, so screen examples you find online just work.
