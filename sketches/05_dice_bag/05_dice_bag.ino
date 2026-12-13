/*
  ================================================================
  PROJECT 5: DICE BAG
  Roll for Initiative: Build Your Own Digital D20 (KidzMash 2027)
  ================================================================

  WHAT IT DOES
    Power on: a dragon flies in, breathes fire, and reveals "KidzMash D20".
    Then:
      DIE-TYPE button -> pick your die: D2, D4, D6, D8, D10, D12, D20
      ROLL button     -> roll it!
      Highest number on that die -> WHITE LED (critical!)
      A 1                        -> BLUE LED  (fumble!)

  FILES IN THIS SKETCH
    05_dice_bag.ino  <- you are here
    dragon.h         <- the dragon pictures and animation (open its tab!)

  WIRING  (UNPLUG the USB cable first!)  Keep Projects 2, 3 and 4 wired.
    ADD the DIE-TYPE button: one leg -> GPIO 18, the other leg -> GND

    Full list for the finished dice bag:
      ROLL button      GPIO 4  -> button -> GND
      DIE-TYPE button  GPIO 18 -> button -> GND
      White LED        GPIO 25 -> long leg, short leg -> GND
      Blue LED         GPIO 26 -> long leg, short leg -> GND
      OLED             SDA -> 21, SCL -> 22, VCC -> 3V3, GND -> GND

  ----------------------------------------------------------------
  LEVEL UP:   Make the dragon breathe fire to reveal EVERY roll.
              Hint: in rollDie(), replace showNumber(result) with
                dragonBreathReveal(display, dieName.c_str(), 1, resultText.c_str(), 3);
              (Copy the two String lines from showNumber() first.)
  BOSS LEVEL: Pick one:
              A) Draw your own sprite in dragon.h (instructions inside).
              B) Is it fair? Roll 10,000 times in a loop, count how many
                 of each number you get, and print the counts. Open
                 Tools > Serial Plotter to see them as a graph.
  ----------------------------------------------------------------
*/

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include "bootloader_random.h"  // switches on the chip's extra noise source

// ---- Pins ----
const int ROLL_BUTTON     = 4;
const int DIE_TYPE_BUTTON = 18;
const int WHITE_LED       = 25;  // highest number: critical!
const int BLUE_LED        = 26;  // a 1: fumble!
const int SDA_PIN         = 21;
const int SCL_PIN         = 22;

// ---- Screen ----
const int SCREEN_WIDTH   = 128;
const int SCREEN_HEIGHT  = 32;
const int SCREEN_ADDRESS = 0x3C;
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

// dragon.h needs the screen library above, so we include it after.
#include "dragon.h"

// ---- The dice bag ----
// An ARRAY is a list. DICE[0] is 2, DICE[1] is 4 ... DICE[6] is 20.
const int DICE[] = {2, 4, 6, 8, 10, 12, 20};
const int NUMBER_OF_DICE = 7;
int dieIndex = 6;  // start on the D20 (position 6 in the list)

// How many sides does the chosen die have?
int sides() {
  return DICE[dieIndex];
}

// Draw the die name small in the corner and a number big in the middle.
void showNumber(int number) {
  // Turn numbers into text, like 20 -> "D20" and 17 -> "17".
  String dieName = "D" + String(sides());
  String resultText = String(number);

  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);

  display.setTextSize(1);
  display.setCursor(0, 0);
  display.print(dieName);

  display.setTextSize(4);                               // 24 x 32 px digits
  int x = (SCREEN_WIDTH - (int)resultText.length() * 24) / 2;  // center it
  display.setCursor(x, 2);
  display.print(resultText);

  display.display();
}

// Show which die is picked, ready to roll.
void showDie() {
  String dieName = "D" + String(sides());

  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);

  display.setTextSize(3);
  int x = (SCREEN_WIDTH - (int)dieName.length() * 18) / 2;   // 18 px per letter
  display.setCursor(x, 0);
  display.print(dieName);

  display.setTextSize(1);
  display.setCursor(34, 24);
  display.print("press ROLL");

  display.display();
}

// Roll the chosen die: tumble for a moment, then land on the result.
int rollDie() {
  for (int i = 0; i < 10; i++) {
    showNumber(random(1, sides() + 1));  // the fun tumble
    delay(40);
  }

  int result = random(1, sides() + 1);   // 1 up to and including sides()
  showNumber(result);
  return result;
}

// White for the highest number on the die, blue for a 1.
void showCriticalLights(int result) {
  digitalWrite(WHITE_LED, result == sides() ? HIGH : LOW);
  digitalWrite(BLUE_LED,  result == 1       ? HIGH : LOW);
}

void lightsOff() {
  digitalWrite(WHITE_LED, LOW);
  digitalWrite(BLUE_LED, LOW);
}

// Wait until a button is let go. The short delays let the button's
// metal contacts stop bouncing, so one press counts as one press.
void waitForRelease(int pin) {
  delay(30);
  while (digitalRead(pin) == LOW) {
    delay(10);
  }
  delay(30);
}

void setup() {
  Serial.begin(115200);

  // Real randomness from the chip's electrical noise (Wi-Fi stays off).
  bootloader_random_enable();

  pinMode(ROLL_BUTTON, INPUT_PULLUP);      // pressed reads LOW
  pinMode(DIE_TYPE_BUTTON, INPUT_PULLUP);  // pressed reads LOW
  pinMode(WHITE_LED, OUTPUT);
  pinMode(BLUE_LED, OUTPUT);

  Wire.begin(SDA_PIN, SCL_PIN);
  if (!display.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS)) {
    Serial.println("Screen not found at 0x3C. Check the 4 OLED wires!");
    while (true) delay(1000);
  }

  dragonIntro(display);  // the power-on show (see dragon.h)
  showDie();
}

void loop() {
  // DIE-TYPE pressed? Move to the next die in the bag.
  if (digitalRead(DIE_TYPE_BUTTON) == LOW) {
    dieIndex = dieIndex + 1;
    if (dieIndex >= NUMBER_OF_DICE) {
      dieIndex = 0;  // past the D20? wrap around to the D2
    }
    lightsOff();
    showDie();
    waitForRelease(DIE_TYPE_BUTTON);
  }

  // ROLL pressed? Roll the chosen die.
  if (digitalRead(ROLL_BUTTON) == LOW) {
    int result = rollDie();
    showCriticalLights(result);

    Serial.print("D");
    Serial.print(sides());
    Serial.print(" rolled ");
    Serial.println(result);

    waitForRelease(ROLL_BUTTON);
  }
}
