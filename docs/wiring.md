# Wiring diagrams

**Unplug the USB cable before you add or move any wire.** Plug it back in when
you're done and ready to upload.

Each project keeps the wires from the one before, so you only add a few each time.

## Breadboard basics

- Stand the breadboard up tall, like the pictures: rows **1 to 30** go top to bottom,
  columns **a to e** and **f to j** sit on each side of the middle gap.
- Push the ESP8266 into **rows 16 to 30**, antenna up and USB plug hanging off the
  bottom. Its left pins go in column **b** and its right pins in column **i**, so
  column **j** stays free next to every right-hand pin. Every wire to the board
  plugs into column **j**, beside the pin's printed label (D5, D7…).
- The two long lines on the right are the power rails: **red (+)** carries 3V3 and
  **blue (-)** is the **GND rail**. Every part's ground wire goes to the blue rail.
- In each row, the 5 holes **a to e** are joined, and the 5 holes **f to j** are joined.
  Holes across the middle gap are not.
- Buttons and LEDs sit on the right side (columns **f to j**) with their legs in two
  different rows. A button's two rows are one row apart: one row is wired to the board
  pin, the other to the blue (-) rail. Each LED's long leg (+) goes in the row that's
  wired to the board pin.

## Project 1: Blink

No wiring. The tiny blue light on the silver chip (top corner, by the gold antenna) blinks. The code calls it D4 because it is wired to the same pin inside the board.

![The ESP8266 board: the tiny blue light on the silver chip is circled](img/wiring-p1.svg)

## Project 2: Button light

| Part | Leg | Goes to |
|------|-----|---------|
| GND rail (blue -) | | board **GND** (row 29) |
| ROLL button | one leg | **D5** |
| ROLL button | other leg | GND rail |
| White LED | long leg (+) | **D7** |
| White LED | short leg (-) | GND rail |

![Project 2 wiring](img/wiring-p2.svg)

## Project 3: Hello KidzMash

Keep Project 2. First add one wire from the board's **3V3** pin (row 30, column j) to the **red (+)** rail. Then add the screen, pins in column c, rows 2 to 5:

| OLED pin | Goes to |
|----------|---------|
| GND | GND rail |
| VCC | red (+) rail, wired to the board's **3V3** (row 30). Not 5V! |
| SCL (printed **SCK** on some screens) | **D1** |
| SDA | **D2** |

![Project 3 wiring](img/wiring-p3.svg)

## Project 4: Roll a D20

Keep Projects 2 and 3. Add the blue LED:

| Part | Leg | Goes to |
|------|-----|---------|
| Blue LED | long leg (+) | **D0** |
| Blue LED | short leg (-) | GND rail |

![Project 4 wiring](img/wiring-p4.svg)

## Project 5: Dice bag

Keep everything. Add the second button:

| Part | Leg | Goes to |
|------|-----|---------|
| DIE-TYPE button | one leg | **D6** |
| DIE-TYPE button | other leg | GND rail |

![Project 5 wiring](img/wiring-p5.svg)

## The finished dice bag: every wire

| From | To | What it does |
|------|----|--------------|
| board GND (row 29) | blue (-) rail | shared ground |
| board 3V3 (row 30) | red (+) rail | screen power |
| D5 | ROLL button → GND rail | rolls the die |
| D6 | DIE-TYPE button → GND rail | picks the die |
| D7 | white LED long leg; short leg → GND rail | lights on the highest number |
| D0 | blue LED long leg; short leg → GND rail | lights on a 1 |
| red (+) rail | OLED VCC | powers the screen |
| D2 | OLED SDA | screen data |
| D1 | OLED SCL | screen clock |
| GND rail | OLED GND | screen ground |

## Why no resistors on the LEDs?

Most LED projects need a resistor (220 to 330 Ω) to stop too much current flowing.
This board's pins give 3.3 volts, and white and blue LEDs need about 3 volts to light,
so only a small current flows. **This trick only works with white or blue LEDs on a
3.3 V board.** With red, yellow or green LEDs, or on a 5 V board like an Arduino Uno,
always use a resistor.

## Why these pins?

- The code uses the **D labels printed on the board** (`D5`, `D7`…), so you can match code to pins by eye.
- D3, D4 and D8 are checked by the board when it starts up, so no buttons or LEDs go there.
- D0 can't use the built-in pull-up resistor a button needs, so it drives the blue LED instead.
- D1 and D2 are the ESP8266's usual I2C pins, so screen examples you find online just work.
