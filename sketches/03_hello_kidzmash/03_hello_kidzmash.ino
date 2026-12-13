/*
  ================================================================
  PROJECT 3: HELLO KIDZMASH
  Roll for Initiative: Build Your Own Digital D20 (KidzMash 2027)
  ================================================================

  WHAT IT DOES
    1. Scans the I2C wires and prints every device it finds on the
       Serial Monitor. Your screen should answer at address 0x3C.
    2. Writes "Hello KidzMash" on the little OLED screen.

  WHAT IS I2C? (say "eye-squared-see")
    Two wires that let the chip talk to many devices:
      SDA = the DATA wire (the words)
      SCL = the CLOCK wire (the beat, so both sides stay in step)
    Every device has an ADDRESS, like a house number. Our screen lives at 0x3C.

  WIRING  (UNPLUG the USB cable first!)  Keep Project 2's wires in place.
    OLED GND -> GND (blue rail)
    OLED VCC -> 3V3        (3.3 volts, NOT 5V)
    OLED SCL -> D1
    OLED SDA -> D2

  LIBRARIES (install once: Tools > Manage Libraries...)
    "Adafruit SSD1306"  (say yes when it asks to install Adafruit GFX too)

  SEE THE SCAN
    Tools > Serial Monitor, set the speed to 115200 baud, then press the
    EN (reset) button on the board to run the scan again.

  ----------------------------------------------------------------
  LEVEL UP:   Add your own name in big text, centered on the screen.
              Hint: at text size 2, each letter is 12 pixels wide.
              x = (128 - 12 * number_of_letters) / 2
  BOSS LEVEL: Make a scrolling banner. Look up startscrollleft() in the
              Adafruit SSD1306 library, or move the text 1 pixel at a
              time inside loop().
  ----------------------------------------------------------------
*/

#include <Wire.h>              // the chip's built-in I2C helper
#include <Adafruit_GFX.h>      // drawing tools: text, lines, shapes
#include <Adafruit_SSD1306.h>  // the driver for our OLED screen

// Our screen: 0.91 inch, 128 pixels wide, 32 pixels tall.
const int SCREEN_WIDTH   = 128;
const int SCREEN_HEIGHT  = 32;
const int SCREEN_ADDRESS = 0x3C;  // the screen's I2C "house number"

// I2C pins on the ESP8266 (the labels printed on the board)
const int SDA_PIN = D2;
const int SCL_PIN = D1;

// Make a screen object called "display". -1 means "no reset wire".
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

// Knock on every I2C address (1 to 126) and print who answers.
void scanI2C() {
  Serial.println("Scanning I2C...");
  int found = 0;

  for (int address = 1; address < 127; address++) {
    Wire.beginTransmission(address);       // knock on the door
    if (Wire.endTransmission() == 0) {     // 0 means "someone answered!"
      Serial.print("  Found a device at 0x");
      if (address < 16) Serial.print("0");
      Serial.println(address, HEX);        // print the address in hex
      found++;
    }
  }

  if (found == 0) {
    Serial.println("  Nothing found. Check SDA->D2, SCL->D1, VCC->3V3, GND.");
  }
}

void setup() {
  Serial.begin(115200);
  delay(500);  // give the Serial Monitor a moment to connect

  // Start I2C on our two pins, then look for devices.
  Wire.begin(SDA_PIN, SCL_PIN);
  scanI2C();

  // Wake up the screen. If it does not answer, say so and stop here.
  if (!display.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS)) {
    Serial.println("Screen not found at 0x3C. Check the 4 OLED wires!");
    while (true) {
      delay(1000);  // stop forever (fix the wires, then press EN)
    }
  }

  display.clearDisplay();               // erase everything (in memory)
  display.setTextColor(SSD1306_WHITE);  // our pixels glow white

  display.setTextSize(2);               // size 2: letters 12 x 16 pixels
  display.setCursor(34, 0);             // x = 34, y = 0 (top line)
  display.println("Hello");

  display.setCursor(16, 16);            // second line, 16 pixels down
  display.println("KidzMash");

  display.display();                    // NOW send it to the screen!
  Serial.println("Hello KidzMash is on the screen.");
}

void loop() {
  // Nothing to do over and over. The words stay on the screen.
}
