"""
   *
   **
   ***
   ****
   *****
   """ #print this


row = int(input("Enter no of rows : "))
#columns = int(input("Enter no of columns : "))
symbol = input("enter the symbol : ")
for x in range(row):
    for y in range (x+1): # (1,x+1)= 1 to x tk.
        print(symbol, end = "")

    print()      

"""

Your code:


row = int(input("Enter no of rows : "))
symbol = input("Enter the symbol : ")

for x in range(row):
    for y in range(row + 1):
        print(symbol, end="")
    print()
```

### Suppose you enter:


rows = 5
symbol = *
```

Here's what happens:

* Outer loop: `range(5)` → runs **5 times** (`x = 0, 1, 2, 3, 4`)
* Inner loop: `range(row + 1)` → `range(6)` → always runs **6 times**

So every row prints **6 stars**.

Output:

```text
******
******
******
******
******
```

This is a **rectangle**, not a triangle.

---

## Why did the triangle work before?

You had:

```python
for y in range(x + 1):
```

Here, the number of iterations depends on `x`.

| x | range(x+1) | Stars |
| - | ---------- | ----- |
| 0 | range(1)   | *     |
| 1 | range(2)   | **    |
| 2 | range(3)   | ***   |
| 3 | range(4)   | ****  |
| 4 | range(5)   | ***** |

Since `x` increases every row, the number of stars also increases.

---

## Compare these two

### Rectangle

```python
for x in range(row):
    for y in range(row):
        print("*", end="")
    print()
```

Output:

```text
*****
*****
*****
*****
*****
```

---

### Triangle

```python
for x in range(row):
    for y in range(x + 1):
        print("*", end="")
    print()
```

Output:

```text
*
**
***
****
*****
```

---

### Rule to remember

The **inner loop controls how many symbols are printed in one row**.

* `range(row)` → same number every row → rectangle
* `range(x + 1)` → increases every row → triangle
* `range(row - x)` → decreases every row → inverted triangle

The outer loop only decides **how many rows** to print; the inner loop decides **how many symbols appear on each row**.
"""