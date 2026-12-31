# 01.2 · How a price total is calculated

> Invented example showing the level of detail. Not from any real project.

**Time:** 15 minutes · **Before this:** functions and lists
**Files:** `shop/cart.py`

## Read

A shopping bill is each price multiplied by its quantity, all added together. This project does that in one function, `total`.

## Do

Before running anything, write down what `total([(20, 2), (5, 3)])` returns. Then copy the function into `practice/total.py`, add `print(total([(20, 2), (5, 3)]))` and run it.

## Check

Predicted, not run: `55`.

## Line by line

<!-- source: shop/cart.py:1-2 -->
```python
def total(items):
    return sum(price * qty for price, qty in items)
```

- **Line 1:** `items` is a list of (price, quantity) pairs.
- **Line 2:** unpacks each pair, multiplies, and `sum` adds the results.

## If it didn't work

| You see | It means | Try |
|---|---|---|
| `NameError` | The function is not in your file | Paste it above the `print` |

## Quiz

1. What does `total([])` return?
2. What is one pair in `items`?
3. What breaks if a quantity is the text `"2"` and the price is a decimal such as `2.5`?

<details><summary>Quiz answers</summary>

1. `0`.
2. A price and a quantity.
3. Python raises `TypeError`: a float cannot be multiplied by text.

</details>
