/*
  ================================================================
  PROJECT 1: BLINK
  Roll for Initiative: Build Your Own Digital D20 (KidzMash 2027)
  ================================================================

  WHAT IT DOES
    Makes the little blue light on your ESP8266 board flash on and off.

  WHY IT MATTERS
    This is the "Hello, world!" of hardware. If this works, you know:
      - your laptop can talk to the board (the USB cable carries data),
      - the Arduino IDE is set up correctly,
      - and YOUR code is running on a real computer chip.

  WIRING
    None! The tiny blue light on the silver chip is already wired to D4 inside.
    Surprise: this light is wired "backwards". LOW turns it ON.

  TRY IT
    1. Pick the board: Tools > Board > esp8266 > NodeMCU 1.0 (ESP-12E Module)
    2. Pick the port:  Tools > Port > (the one that appears when you plug in)
    3. Click Upload (the right-arrow button). Watch the blue light!

  ----------------------------------------------------------------
  LEVEL UP:   Change WAIT_TIME to make it blink faster or slower.
              (Smaller number = faster. 1000 milliseconds = 1 second.)
  BOSS LEVEL: Flash your initials in Morse code.
              Dot = short flash (200 ms), dash = long flash (600 ms),
              pause 200 ms between flashes and 600 ms between letters.
              Hint: write a function called dot() and one called dash().
  ----------------------------------------------------------------
*/

// A "constant" is a name for a number that never changes.
// The tiny blue light on the silver chip is wired to D4 inside the board.
const int LED_PIN = D4;     // the on-board blue LED is wired to D4
// How long the light stays on (and off), in milliseconds.
// LEVEL UP: change this number, upload again, and watch what happens.
const int WAIT_TIME = 500;  // 500 ms = half a second
// setup() runs ONE time, right after the board powers on or resets.
void setup() {
  // Pins can be INPUTs (they listen) or OUTPUTs (they act).
  // We want pin D4 to control the LED, so it is an OUTPUT.
  pinMode(LED_PIN, OUTPUT);
}

// loop() runs over and over, forever, as fast as the chip can go.
void loop() {
  digitalWrite(LED_PIN, LOW);   // this light is backwards: LOW = ON
  delay(WAIT_TIME);             // wait (the chip does nothing else)
  digitalWrite(LED_PIN, HIGH);  // HIGH = OFF for this light
  delay(WAIT_TIME);             // wait again, then loop() starts over
}
