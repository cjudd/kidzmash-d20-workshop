/*
  ================================================================
  PROJECT 2: BUTTON LIGHT
  Roll for Initiative: Build Your Own Digital D20 (KidzMash 2027)
  ================================================================

  WHAT IT DOES
    Hold the ROLL button and the white LED turns on. Let go: it turns off.

  THE BIG IDEA: INPUT -> DECIDE -> OUTPUT
    Every gadget you own works this way:
      INPUT  (a sensor or button)  ->  your code DECIDES  ->  OUTPUT (light, screen, motor)

  WIRING  (UNPLUG the USB cable before you change any wires!)
    ROLL button:  one leg -> GPIO 4,  the other leg -> GND (blue rail)
    White LED:    long leg (+) -> GPIO 25,  short leg (-) -> GND (blue rail)

    No resistor on the LED? That is OK here ONLY because this board uses
    3.3 volts and white/blue LEDs need about 3 volts, so very little extra
    current flows. On a 5 V board, or with red or green LEDs, ALWAYS add a
    220 to 330 ohm resistor.

  WHY DOES "PRESSED" READ LOW?
    INPUT_PULLUP turns on a resistor hidden inside the chip. It gently pulls
    the pin up to 3.3 V (HIGH) when nothing is happening. Pressing the button
    connects the pin straight to GND, so it reads 0 V (LOW).
      Not pressed -> HIGH        Pressed -> LOW
    Bonus: you need no extra parts, just two wires per button.

  ----------------------------------------------------------------
  LEVEL UP:   Make it a TOGGLE: press once for ON, press again for OFF.
              Hint: remember the last button state in a variable and only
              act when it changes from HIGH to LOW.
  BOSS LEVEL: Count presses and print the count on the Serial Monitor
              (Tools > Serial Monitor, 115200 baud). Press ONCE. Does the
              count sometimes jump by 2 or 3? That is "button bounce": the
              metal contacts wobble for a few milliseconds. How could you fix it?
  ----------------------------------------------------------------
*/

const int ROLL_BUTTON = 4;   // ROLL button: GPIO 4 -> button -> GND
const int WHITE_LED   = 25;  // white LED: GPIO 25 -> long leg, short leg -> GND

void setup() {
  // INPUT_PULLUP = listen on this pin, with the hidden pull-up resistor ON.
  pinMode(ROLL_BUTTON, INPUT_PULLUP);

  // The LED pin pushes power out, so it is an OUTPUT.
  pinMode(WHITE_LED, OUTPUT);

  // Open a "chat line" back to the laptop so we can print messages.
  // The Serial Monitor must be set to the same speed: 115200.
  Serial.begin(115200);
  Serial.println("Project 2: hold the ROLL button!");
}

void loop() {
  // INPUT: read the button. The answer is HIGH or LOW.
  int buttonState = digitalRead(ROLL_BUTTON);

  // DECIDE + OUTPUT: pressed reads LOW (see the note at the top).
  if (buttonState == LOW) {
    digitalWrite(WHITE_LED, HIGH);  // pressed -> light ON
  } else {
    digitalWrite(WHITE_LED, LOW);   // not pressed -> light OFF
  }
}
