# Sigil 2: The Merchant Arrives

*Now that you've determined what you need and how much it should cost, it's time to deal with the merchant. You have 85 gold coins.*

---

## Objective

The merchant is here. Now you need to tell him how much of each item you need.

**Merchant's Prices:**
```
Healing Herbs — 4 gold per bundle
Moon Salt — 6 gold per jar
Potion Vial Packs — sold in packs of 5 for 9 gold
Individual Vials - 2 gold per vial
```

**Discount:** 12 gold off the total

**Tax:** 8% of the total - be sure he applies this after the discount

---

**Need to Purchase:**
```
Healing Herbs — 7 bundles
Moon Salt — 4 jars
Potion Vial Packs — 3 packs
Individual Vials - 2 vials
```

**Grandmother left you 85 gold coins**

---

Your program should:

1. Using `input()`, ask how many of each item you'd like to purchase
2. Calculate the subtotal, apply the discount, then apply the tax
3. Print a formatted receipt
4. Bonus challenge: Print a bool value that reflects whether you can afford it or not (based on the final total and the gold amount your grandma left you)

## Expected Output
```
How many herb bundles? 7
How many moon salt jars? 4
How many vial packs? 3
How many individual vials? 2

--------------------------
   Merchant's Receipt
--------------------------
Herb bundles (7): 28 gold
Moon salt jars (4): 24 gold
Potion vial packs (3): 27 gold
Individual potion vials (2): 4 gold

Subtotal: 83 gold
After discount: 71 gold
Final total after tax:  76.68 gold

Can afford: True
```

---

## Tips
- `input()` always returns a string - you'll need to convert quantities before doing any math
- We haven't covered comparison operators yet, but comparing numbers with `<` or `>`, and `<=` or `>=` returns a bool value just like comparing with `==` does
---

## Solution
A sample solution is available [here](solution.py). Give it a try before peeking — the magic only works if **you** do the work.

---
