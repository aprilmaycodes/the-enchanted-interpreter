# Sigil 1: A Steady Flame
*Beneath the lantern is a small brass gauge. Its needle rises and falls with the flame, measuring the magical energy flowing into it.*

*A slip of parchment tucked into your grandma's journal explains what to do: when the energy is low, feed the flame. When it's too high, release the excess. When the level is right, leave it alone.*

*The instructions seem simple enough. You'll need to restore the sigil so the lantern can choose the right action for itself.*

---

## Objective
The lantern needs to respond differently depending on how much magical energy it's receiving. Write a program that reads the energy level and determines what action to take.

Grandma's notes give you the following instructions:

**Energy Levels:**
```
Below 30 — Too low. Feed the flame.
30 through 70 — Just right. Leave the flame alone.
Above 70 — Too high. Release the excess energy.
```
The gauge measures energy from 0 to 100. For this challenge, you can assume the user enters a whole number within that range.

---
Your program should:
1. Using input(), ask for the lantern's current energy level
2. Convert the response to an integer
3. Use if, elif, and else to decide which action to take
4. Print the energy level and the appropriate instruction


Only one instruction should be printed each time the program runs.

### Expected Output
Here are three separate runs with different energy levels:

```
What is the lantern's energy level? 20

-------------------------------
        Lantern's Gauge
-------------------------------
Energy level: 20
The flame is too weak. Feed the flame.
```
```
What is the lantern's energy level? 50

-------------------------------
        Lantern's Gauge
-------------------------------
Energy level: 50
The flame is steady. Leave it alone.
```
```
What is the lantern's energy level? 85

-------------------------------
        Lantern's Gauge
-------------------------------
Energy level: 85
The flame is too strong. Release the excess energy.
```
### Tips
- input() always returns a string — you'll need to convert it before comparing it with numbers
- Think about the order of your conditions. If the first condition is false, what do you already know about the energy level?
- You can solve this with comparisons and `if`, `elif`, and `else` — you don't need `and` or `or` yet
- Test the edges as well as the examples. Try 29, 30, 70, and 71. Both 30 and 70 should leave the flame alone


## Solution
A sample solution is available [here](solution.py). Give it a genuine try before peeking — the magic only works if **you** do the work.