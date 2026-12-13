/*
  ================================================================
  PROJECT 4: ROLL A D20
  Roll for Initiative: Build Your Own Digital D20 (KidzMash 2027)
  ================================================================

  WHAT IT DOES
    Press ROLL: the screen tumbles through numbers, then lands on 1 to 20.
      Roll a 20 (a "natural 20", critical hit!)  -> the WHITE LED lights.
      Roll a 1  (a "natural 1", fumble!)         -> the BLUE LED lights.

  WIRING  (UNPLUG the USB cable first!)  Keep Projects 2 and 3 wired.
    ADD the blue LED:  long leg (+) -> GPIO 26,  short leg (-) -> GND (blue rail)

    Full list for this project:
      ROLL button  GPIO 4  -> button -> GND
      White LED    GPIO 25 -> long leg, short leg -> GND
      Blue LED     GPIO 26 -> long leg, short leg -> GND
      OLED         SDA -> 21, SCL -> 22, VCC -> 3V3, GND -> GND

  WHERE DO THE RANDOM NUMBERS COME FROM?
    The ESP32 has a built-in random number maker. It is part of the chip,
    and nobody (not even the chip) can predict what it picks next.
    On the ESP32, random() asks that built-in maker for a number...
    UNLESS you call randomSeed(). (See SEED_DEMO below.)
    The random maker works best when Wi-Fi is on. We keep Wi-Fi off,
    so setup() turns on the chip's backup random maker with
    bootloader_random_enable(). Now every roll is a real surprise.

  SEED DEMO (we do this together as a room)
    1. Change SEED_DEMO from false to true. Upload.
    2. Roll 5 times and write the numbers down. Compare with your neighbors!
    3. Change it back to false, upload, and roll again. What changed? Why?

  ----------------------------------------------------------------
  LEVEL UP:   Show "CRITICAL!" on a 20 and "FUMBLE" on a 1, under the number.
  BOSS LEVEL: 1. Hold ROLL down to keep rolling every half second.
                 (Hint: change waitForRelease() so it gives up after 500 ms.)
              2. Replace the delay() "wobble waits" with real debouncing
                 using millis(), so the chip never sits doing nothing.
  ----------------------------------------------------------------
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include "bootloader_random.h"  // turns on the chip's backup random maker

// ---- Pins (same as the wiring list above) ----
const int ROLL_BUTTON = 4;
const int WHITE_LED   = 25;  // natural 20: critical hit
const int BLUE_LED    = 26;  // natural 1: fumble
const int SDA_PIN     = 21;
const int SCL_PIN     = 22;

// ---- Screen ----
const int SCREEN_WIDTH   = 128;
const int SCREEN_HEIGHT  = 32;
const int SCREEN_ADDRESS = 0x3C;
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

// ---- Our die ----
const int SIDES = 20;

// SEED DEMO: true = use the math formula, started from the number 42.
// Every board then rolls the SAME "random" numbers. false = the chip picks.
const bool SEED_DEMO = false;

// Draw "D20" small in the corner and a number big in the middle.
void showNumber(int number) {
  display.clearDisplay();

  display.setTextSize(1);        // small letters: 6 x 8 pixels
  display.setCursor(0, 0);
  display.print("D");
  display.print(SIDES);

  display.setTextSize(4);        // BIG digits: 24 x 32 pixels each
  int digits = (number >= 10) ? 2 : 1;
  int x = (SCREEN_WIDTH - digits * 24) / 2;  // center it
  display.setCursor(x, 2);
  display.print(number);

  display.display();
}

// Roll the die: tumble for a moment, then land on the real result.
int rollDie() {
  // The tumble is just for fun: flash 10 quick random numbers.
  for (int i = 0; i < 10; i++) {
    showNumber(random(1, SIDES + 1));
    delay(40);
  }

  // random(1, 21) gives 1, 2, 3 ... 20. (The top number is NOT included.)
  int result = random(1, SIDES + 1);
  showNumber(result);
  return result;
}

// Turn on the right LED for a natural 20 or a natural 1.
void showCriticalLights(int result) {
  digitalWrite(WHITE_LED, result == SIDES ? HIGH : LOW);  // 20 -> white ON
  digitalWrite(BLUE_LED,  result == 1     ? HIGH : LOW);  // 1  -> blue ON
}

// Wait until the player lets go of a button.
// The metal inside a button BOUNCES for a few milliseconds when it is
// pressed or released, so one press can look like several. The short
// "wobble waits" let the bounce settle down.
void waitForRelease(int pin) {
  delay(30);                       // wobble wait (press)
  while (digitalRead(pin) == LOW) {
    delay(10);                     // still held down: keep waiting
  }
  delay(30);                       // wobble wait (release)
}

void setup() {
  Serial.begin(115200);

  // Let the chip pick real random numbers (see the note at the top).
  bootloader_random_enable();

  // SEED DEMO: randomSeed() switches random() to a math formula that
  // always gives the same list of numbers for the same starting "seed".
  if (SEED_DEMO) {
    randomSeed(42);
  }

  pinMode(ROLL_BUTTON, INPUT_PULLUP);  // pressed reads LOW
  pinMode(WHITE_LED, OUTPUT);
  pinMode(BLUE_LED, OUTPUT);

  Wire.begin(SDA_PIN, SCL_PIN);
  if (!display.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS)) {
    Serial.println("Screen not found at 0x3C. Check the 4 OLED wires!");
    while (true) delay(1000);
  }

  // Ready screen
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(2);
  display.setCursor(0, 0);
  display.println("Press");
  display.println("ROLL!");
  display.display();
}

void loop() {
  // INPUT: is ROLL pressed? (Pressed reads LOW.)
  if (digitalRead(ROLL_BUTTON) == LOW) {
    // DECIDE + OUTPUT: roll, show it, light the critical LEDs.
    int result = rollDie();
    showCriticalLights(result);

    Serial.print("Rolled a ");
    Serial.println(result);

    waitForRelease(ROLL_BUTTON);  // one press = one roll
  }
}
