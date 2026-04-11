# The Preservation Ritual

*The sigils along the supply shelves glow together now. On one of the shelves you find a recipe, legible, but barely. The parchment is soft with age, the ink fading. The measurements are in old units, ones your grandmother knew but likely no one else remembers. Luckily there is a conversion table on the back.*

*It's time to make something that lasts*

---

## Objectives
Write a program that transcribes your grandmother's old recipe into a modern, scaled version.

The original recipe makes **1 jar of healing salve** and reads:
 - 3 pinch-weights of moon-salt
 - 2 gills of healing herb oil

The conversion chart says:
 - 1 pinch-weight = 2 teaspoons
 - 1 gill = .5 cups

Your program should:
1. Ask how many jars you want the new recipe to produce
2. Scale all ingredients to match that yield
3. Convert all measurements into modern units
4. Print a clean, formatted recipe card

## Example Output
```
How many jars should the recipe produce? 4

------------------------
GRANDMA'S HEALING SALVE
Yield: 4 jars
------------------------

    Moon Salt: 24 teaspoons
    Healing Herb Oil: 4.0 Cups

Store in a cool dark place
------------------------
```

---
## Tips
- `input()` returns a string — you'll need to convert it before your math will work

---

## Solution
A sample solution is available [here](solution.py). Give it try before peeking - the magic only works if **you** do the work.

---
