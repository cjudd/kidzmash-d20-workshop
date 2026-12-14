# Challenges and take-home quests

Every project has three levels. Everyone does the **core**. Finished early? Try the
**level up**, then the **boss level**. Hints are in the comments at the top of each sketch.

| Project | Core (everyone) | Level up | Boss level |
|---------|-----------------|----------|------------|
| 1. Blink | Blink the board's blue light | Change the speed | Flash your initials in Morse code |
| 2. Button light | Hold ROLL, the white LED lights | Toggle: press once for on, again for off | Count your button presses. Does the board ever count one press as two? Find out why! |
| 3. Hello KidzMash | Find the screen at 0x3C, then say "Hello KidzMash" | Your name in big centered text | A scrolling banner |
| 4. Roll a D20 | ROLL shows 1 to 20; white LED on a 20, blue on a 1 | Show "CRITICAL!" and "FUMBLE" | Hold to keep rolling, and debounce with `millis()` |
| 5. Dice bag | Dragon intro, then DIE-TYPE picks D2 to D20 and ROLL rolls it | The dragon breathes fire to reveal every roll | Draw your own sprite, or roll 10,000 times and graph it: is it fair? |

## The seed experiment

In Project 4, find `const bool SEED_DEMO = false;` and change `false` to `true`. Upload,
roll five times, and write the numbers down. Compare with a friend who did the same thing.

- **What happened?** Every board rolled the same numbers in the same order.
- **Why?** `randomSeed(42)` switches to a math formula. Same starting number (the seed),
  same formula, same answers. It only *looks* random.
- **Change it back to `false`.** Now the ESP8266's built-in random number maker picks each roll.
  Nobody can predict it, not even the chip.

## Take-home quests

Your kit is yours. Try these at home:

| Quest | Level | What to build |
|-------|-------|---------------|
| Advantage and disadvantage | Core | Roll two D20s, keep the higher one (advantage) or the lower one (disadvantage). Show both. |
| D100 | Level up | Add a D100 to the dice bag. (Hint: the list of dice is called `DICE`.) |
| Roll history | Boss level | Remember your last 10 rolls and show the average on the screen. |

### Ideas for your next gadget

Everything you built today is **input → decide → output**. What else could you control?
A reaction-time game. A secret-knock door alarm. A pet feeder timer. A Morse code
messenger. Pick one and start with what you already know.
