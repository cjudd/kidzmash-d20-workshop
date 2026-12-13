# Troubleshooting checklist

Work down the list **in order**. Most problems are fixed in the first three steps.
When something fixes it, remember which step it was: that's how engineers learn!

## Every project

1. **Unplugged before rewiring?** Unplug USB, check the wires, plug back in.
2. **Right board?** Tools > Board says **NodeMCU 1.0 (ESP-12E Module)**.
3. **Right port?** Tools > Port has one picked. Unplug: which port disappears? That's the board.
4. **Wires in the right holes?** Read each wire aloud with your co-pilot, one at a time,
   against the [wiring table](wiring.md). Check the pin names printed on the board.
5. **Wires pushed all the way in?** Wiggle each one gently.
6. **GND rail connected?** One wire must go from a board **GND** pin to the blue (-) rail.
7. **Upload stuck at `Connecting…`?** Hold the **FLASH** button until it starts uploading.
8. **Still stuck?** Press the **RST** button to restart the board. Then raise your hand.

## The board doesn't show up (no port)

- Try a different USB cable or USB port. Some cables only charge.
- Windows: install the [CH343SER driver](https://www.wch-ic.com/downloads/CH343SER_EXE.html), then unplug and replug.
- Mac with only USB-C: use an adapter.

## The LED won't light

- LEDs only work one way round: **long leg** to the board pin, **short leg** to the GND rail.
- Is it on the right pin? White = **D7**, blue = **D0**.

## The button does nothing

- The button sits on one side of the breadboard with its 4 legs in two rows, one empty row between.
- One of those rows goes to the board pin (ROLL = **D5**, DIE-TYPE = **D6**), the other row to the GND rail.
- **Light always on, or the button does nothing?** Its legs are joined in pairs inside. Pull it out, turn it a quarter turn and push it back in.

## The screen is blank

- Open **Tools > Serial Monitor** at **115200** baud and press **RST**.
  - `Found a device at 0x3C`: wiring is good. Check you uploaded the right sketch.
  - `Nothing found`: check the 4 screen wires.
- Are **SDA and SCL (SCK) swapped**? SDA → **D2**, SCL → **D1**.
- VCC goes to **3V3**, not 5V or GND.
- Did you install the **Adafruit SSD1306** library (and Adafruit GFX)?

## It says "Compilation error"

- Read the first red line. It often names a missing library: install it from the Library Manager.
- Did you delete a `;` or a `}` by accident? Check the line it names, and the line above.
- Still broken? Download a fresh copy of the sketch and try again.

## The numbers repeat every time I restart

You left the seed demo on. In Project 4, set `SEED_DEMO` back to `false` and upload again. (See
[the seed experiment](projects.md#the-seed-experiment).)
