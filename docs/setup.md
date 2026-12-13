# Set up your laptop

You need a **Windows or Mac laptop** and about 15 minutes. Chromebooks can't run
the Arduino IDE. At the workshop, a grown-up co-pilot can run these steps while
you listen to the intro.

## 1. Install the Arduino IDE

1. Go to [arduino.cc/en/software](https://www.arduino.cc/en/software).
2. Download **Arduino IDE 2.3** (or newer) for your computer and install it.
3. Open it. If your computer asks to allow network access or USB drivers, say **Allow**.

## 2. Add the ESP32 boards

1. Click the **Boards Manager** icon on the left (it looks like a circuit board), or
   go to **Tools > Board > Boards Manager…**
2. Search for **esp32**.
3. Find **esp32 by Espressif Systems** and click **Install** (version 3.x).
   It is a big download, so give it a few minutes.

Don't see it? Open **File > Preferences** (on a Mac: **Arduino IDE > Settings**),
paste this into **Additional boards manager URLs**, click OK, and search again:

```
https://espressif.github.io/arduino-esp32/package_esp32_index.json
```

## 3. Add the screen libraries

1. Click the **Library Manager** icon on the left (it looks like books), or go to
   **Tools > Manage Libraries…**
2. Search for **Adafruit SSD1306** and click **Install**.
3. When it asks about extra libraries, click **Install All** (this adds **Adafruit GFX**).

## 4. Plug in the board and pick it

1. Plug the board into your laptop with the micro-USB cable from the kit.
   Newer Macs need a USB-C adapter.
2. **Tools > Board > esp32 > NodeMCU-32S**
3. **Tools > Port >** pick the new one:
   - Mac: it looks like `/dev/cu.usbmodem…`
   - Windows: it looks like `COM3` (the number can be different)

### No port shows up?

- **Windows:** install the USB driver for the board's CH9102 chip:
  [WCH CH343SER driver](https://www.wch-ic.com/downloads/CH343SER_EXE.html).
  Then unplug the board and plug it back in.
- **Any computer:** try another USB cable. Some cables only charge and can't carry data.
- Unplug, count to 3, plug back in, then look at **Tools > Port** again.

## 5. Test it

Open `sketches/01_blink/01_blink.ino` and click **Upload** (the right-arrow button).
When it says **Done uploading**, the blue light on the board blinks. You're ready!

If uploading stops at `Connecting…` for a long time, hold the **BOOT** button on the
board until the upload starts, then let go.

## At home

Everything above works at home too. Your kit is yours, so keep going with the
[take-home quests](projects.md#take-home-quests).
