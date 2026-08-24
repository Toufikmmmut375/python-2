# indexing 
"""This line is one of the most important parts of your encryption program:

```python
index = chars.index(letter)
```

Let's break it down slowly.

## What is `chars`?

Earlier in your code:

```python
chars = string.ascii_letters + string.digits + string.punctuation + " "
chars = list(chars)
```

`chars` becomes a list containing all allowed characters.

For example (simplified):

```python
chars = ['a', 'b', 'c', 'd', 'e', 'f']
```

In reality, your list is much larger, but let's keep it simple.

---

## What is `letter`?

Inside the loop:

```python
for letter in message:
```

If the message is:

```python
message = "cab"
```

then Python processes:

```python
letter = 'c'
```

then

```python
letter = 'a'
```

then

```python
letter = 'b'
```

one at a time.

---

## What does `.index()` do?

The `.index()` method asks:

> "At what position is this item in the list?"

Example:

```python
chars = ['a', 'b', 'c', 'd', 'e']
```

Now:

```python
chars.index('a')
```

returns:

```python
0
```

because `'a'` is at position 0.

---

```python
chars.index('b')
```

returns:

```python
1
```

because `'b'` is at position 1.

---

```python
chars.index('e')
```

returns:

```python
4
```

because `'e'` is at position 4.

---

## Visual representation

```text
Index:   0    1    2    3    4
chars = ['a','b','c','d','e']
```

Think of indexes as house numbers.

```text
House 0 → a
House 1 → b
House 2 → c
House 3 → d
House 4 → e
```

When Python sees:

```python
chars.index('c')
```

it asks:

> "Which house contains 'c'?"

Answer:

```python
2
```

---

## In your encryption code

Suppose:

```python
chars = ['a','b','c','d']
key   = ['#','$','@','%']
```

Notice how both lists have matching positions:

```text
chars    key
-----    -----
a   ->   #
b   ->   $
c   ->   @
d   ->   %
```

Now let's encrypt `"cab"`.

### First iteration

```python
letter = 'c'
```

Find its position:

```python
index = chars.index('c')
```

Result:

```python
index = 2
```

because:

```text
0 -> a
1 -> b
2 -> c
3 -> d
```

---

Now:

```python
key[index]
```

becomes:

```python
key[2]
```

which is:

```python
'@'
```

So:

```text
c → @
```

---

### Second iteration

```python
letter = 'a'
```

Find position:

```python
chars.index('a')
```

returns:

```python
0
```

Then:

```python
key[0]
```

returns:

```python
'#'
```

So:

```text
a → #
```

---

### Third iteration

```python
letter = 'b'
```

Find position:

```python
chars.index('b')
```

returns:

```python
1
```

Then:

```python
key[1]
```

returns:

```python
'$'
```

So:

```text
b → $
```

---

Final encrypted text:

```text
cab → @#$
```

---

## Why do we need the index?

Because `chars` and `key` are connected by position.

```text
chars[0] ↔ key[0]
chars[1] ↔ key[1]
chars[2] ↔ key[2]
chars[3] ↔ key[3]
```

We first find where the original character is in `chars`.

```python
index = chars.index(letter)
```

Then use the same position in `key`.

```python
key[index]
```

This gives us the encrypted character.

---

## A real-world analogy

Imagine two dictionaries:

```text
English      Secret
-------      ------
cat          X1
dog          Y7
bird         K3
```

To encrypt `"dog"`:

1. Find `"dog"` in the English list.
2. It is at position 1.
3. Go to position 1 in the Secret list.
4. Get `"Y7"`.

Your code does exactly the same thing, but with characters instead of words.

### Summary

```python
index = chars.index(letter)
```

means:

> "Find the position (index) of the current letter inside the `chars` list and store that position in the variable `index`."

Then:

```python
key[index]
```

means:

> "Go to the same position in the `key` list and get the encrypted replacement character."

Together, these two lines perform the actual character substitution that makes the encryption work.
"""