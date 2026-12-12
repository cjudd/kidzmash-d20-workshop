/*
  ================================================================
  dragon.h: the power-on dragon for PROJECT 5 (prewritten for you)
  ================================================================

  HOW SCREEN ANIMATION WORKS
    1. A SPRITE is a little picture made of a grid of dots.
       Below, each '#' is a pixel that glows and each '.' stays dark.
       (A computer would store this as 1s and 0s. Same idea!)
    2. ANIMATION is a flipbook: draw a picture, show it, erase it,
       draw it again a tiny bit different, show it... ~30 times a second.
       Our dragon has TWO pictures (wings up, wings down). Swapping them
       while moving right makes it look like it is flying.

  WHAT YOU CAN CALL FROM YOUR SKETCH
    dragonIntro(display);
        The dragon flies in, breathes fire, and the fire reveals
        "KidzMash D20".

    dragonBreathReveal(display, "D20", 1, "17", 3);
        The dragon breathes fire to reveal any two lines of text:
        a small top line and a big bottom line. (LEVEL UP uses this!)

  BOSS LEVEL: DRAW YOUR OWN SPRITE
    Change the '#' and '.' below to draw your own creature.
    Keep every row exactly 32 characters long and keep 24 rows.
    Tip: draw it on graph paper first, 32 squares wide and 24 tall.
*/

#pragma once

#include <Adafruit_SSD1306.h>

const int SPRITE_W = 32;  // every row below is 32 characters wide
const int SPRITE_H = 24;  // and there are 24 rows

// Picture 1 of the flipbook: wings UP
const char* const DRAGON_WINGS_UP[SPRITE_H] = {
  "......#.........................",
  "......##........................",
  "......###.......................",
  "......####......................",
  "......#####.............#.......",
  "......######.............#......",
  "......#######...........####....",
  "......########.........######...",
  "......#.##.####.......###.#####.",
  "..........######......#########.",
  "...........#####.....####.......",
  "........#.#.####.#.######.......",
  "......#####################.....",
  ".....################...........",
  "....##..#############...........",
  "...##....############...........",
  "..##.....############...........",
  "..#.......##......##............",
  "..#.......##......##............",
  "...#.....###.....###............",
  "....##..........................",
  "................................",
  "................................",
  "................................",
};

// Picture 2 of the flipbook: wings DOWN
const char* const DRAGON_WINGS_DOWN[SPRITE_H] = {
  "................................",
  "................................",
  "................................",
  "................................",
  "........................#.......",
  ".........................#......",
  "........................####....",
  ".......................######...",
  "......................###.#####.",
  "......................#########.",
  ".....................####.......",
  "........#.#.#.#.#.#.######......",
  "......#####################.....",
  ".....################...........",
  "....##..#############...........",
  "...##...########.####...........",
  "..##....#######..####...........",
  "..#.....######....##............",
  "..#.....#####.....##............",
  "...#....####.....###............",
  "....##..###.....................",
  "........#.#.....................",
  "................................",
  "................................",
};

// Where the mouth is inside the sprite (fire starts here).
const int MOUTH_X = 27;
const int MOUTH_Y = 10;

// Where the dragon sits once it has landed.
const int DRAGON_HOME_X = 2;
const int DRAGON_HOME_Y = 4;

// Text appears to the right of the dragon, from here to the edge.
const int TEXT_AREA_X = 40;

// Draw one sprite with its top-left corner at (x, y).
// Pixels that land off the screen are simply skipped.
void drawSprite(Adafruit_SSD1306 &d, const char* const sprite[], int x, int y) {
  for (int row = 0; row < SPRITE_H; row++) {
    for (int col = 0; col < SPRITE_W; col++) {
      if (sprite[row][col] == '#') {
        d.drawPixel(x + col, y + row, SSD1306_WHITE);
      }
    }
  }
}

// Draw flickering fire from the mouth out to column "frontX".
// The flame gets wider the further it goes, and random() makes it flicker.
void drawFire(Adafruit_SSD1306 &d, int mouthX, int mouthY, int frontX) {
  for (int x = mouthX; x <= frontX && x < 128; x++) {
    int halfHeight = 1 + (x - mouthX) / 10;   // cone shape
    if (halfHeight > 6) halfHeight = 6;
    for (int y = mouthY - halfHeight; y <= mouthY + halfHeight; y++) {
      if (random(3) == 0) {                   // about 1 pixel in 3 glows
        d.drawPixel(x, y, SSD1306_WHITE);
      }
    }
  }
}

// Draw a line of text centered in the area right of the dragon.
void drawCenteredText(Adafruit_SSD1306 &d, const char* text, int size, int y) {
  int width = strlen(text) * 6 * size;        // each letter is 6 px * size
  int x = TEXT_AREA_X + (128 - TEXT_AREA_X - width) / 2;
  d.setTextSize(size);
  d.setCursor(x, y);
  d.print(text);
}

// Draw the two lines of text (small on top, bigger underneath).
void drawRevealText(Adafruit_SSD1306 &d, const char* top, int topSize,
                    const char* big, int bigSize) {
  d.setTextColor(SSD1306_WHITE);
  drawCenteredText(d, top, topSize, 0);
  drawCenteredText(d, big, bigSize, 9);
}

// The dragon (already at home) breathes fire; the flames uncover the text.
void dragonBreathReveal(Adafruit_SSD1306 &d, const char* top, int topSize,
                        const char* big, int bigSize) {
  int mouthX = DRAGON_HOME_X + MOUTH_X;
  int mouthY = DRAGON_HOME_Y + MOUTH_Y;

  // The fire front moves right 4 pixels per frame.
  for (int front = mouthX; front < 128 + 8; front += 4) {
    d.clearDisplay();
    drawRevealText(d, top, topSize, big, bigSize);
    // Hide the text the fire has not reached yet with a black box.
    d.fillRect(front, 0, 128 - front, 32, SSD1306_BLACK);
    drawSprite(d, DRAGON_WINGS_UP, DRAGON_HOME_X, DRAGON_HOME_Y);
    drawFire(d, mouthX, mouthY, front);
    d.display();
    delay(25);
  }

  // The flames burn out from the mouth outward, leaving the text behind.
  for (int tail = mouthX; tail < 128; tail += 8) {
    d.clearDisplay();
    drawRevealText(d, top, topSize, big, bigSize);
    drawSprite(d, DRAGON_WINGS_UP, DRAGON_HOME_X, DRAGON_HOME_Y);
    drawFire(d, tail, mouthY, 127);
    d.display();
    delay(25);
  }

  // Final picture: dragon plus text, no fire.
  d.clearDisplay();
  drawRevealText(d, top, topSize, big, bigSize);
  drawSprite(d, DRAGON_WINGS_DOWN, DRAGON_HOME_X, DRAGON_HOME_Y);
  d.display();
}

// The full power-on show: fly in, breathe fire, reveal "KidzMash D20".
void dragonIntro(Adafruit_SSD1306 &d) {
  int frame = 0;

  // Fly in from off the left edge (x = -32) to home, flapping as it goes.
  for (int x = -SPRITE_W; x <= DRAGON_HOME_X; x += 2) {
    bool wingsUp = (frame / 3) % 2 == 0;      // flap every 3 frames
    int bob = wingsUp ? -1 : 1;               // bob up and down a little

    d.clearDisplay();
    drawSprite(d, wingsUp ? DRAGON_WINGS_UP : DRAGON_WINGS_DOWN,
               x, DRAGON_HOME_Y + bob);
    d.display();
    delay(30);
    frame++;
  }

  dragonBreathReveal(d, "KidzMash", 1, "D20", 2);
  delay(1500);  // admire the title for a moment
}
