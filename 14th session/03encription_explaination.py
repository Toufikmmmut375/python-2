"""
Great question. I'll explain it as if you've never programmed before.

### First, what is happening in the encryption part?

```python
# ENCRIPT
message = input("ENTER YOUR MESSAGE : ")
cipher_text = ""

for letter in message:
    index = chars.index(letter)
    cipher_text = cipher_text + key[index]

print(f"ciphered text : {cipher_text}")
```

Suppose:

```python
message = "Hi"
```

Then Python sees:

```python
message = ['H', 'i']
```

(not literally a list, but it can be treated as a sequence of characters).

---

# Why is the `for` loop used?

A message can have **1 character, 10 characters, 100 characters, or 1000 characters**.

We need to encrypt **every character** one by one.

Instead of writing:

```python
encrypt first character
encrypt second character
encrypt third character
encrypt fourth character
...
```

we use a loop.

A loop means:

> "Repeat this task until all characters are processed."

That's exactly what `for` does.

---

## Line-by-line explanation

### Step 1

```python
message = input("ENTER YOUR MESSAGE : ")
```

User enters:

```text
Hello
```

Now:

```python
message = "Hello"
```

---

### Step 2

```python
cipher_text = ""
```

Creates an empty string.

Think of it as an empty box where encrypted letters will be stored.

```python
cipher_text = ""
```

Box:

```text
[]
```

Empty.

---

### Step 3

```python
for letter in message:
```

This is the important part.

Python reads:

```python
message = "Hello"
```

and internally does:

```python
letter = 'H'
letter = 'e'
letter = 'l'
letter = 'l'
letter = 'o'
```

one at a time.

So the loop runs **5 times**.

| Iteration | letter |
| --------- | ------ |
| 1         | H      |
| 2         | e      |
| 3         | l      |
| 4         | l      |
| 5         | o      |

---

### Step 4

First iteration:

```python
letter = 'H'
```

Then:

```python
index = chars.index(letter)
```

Python searches for `'H'` inside `chars`.

Example:

```python
chars = ['A','B','C','D','E','F','G','H', ...]
```

'H' is at position:

```python
index = 7
```

---

### Step 5

```python
cipher_text = cipher_text + key[index]
```

Suppose:

```python
key[7] = '$'
```

Then:

```python
cipher_text = "" + "$"
```

Result:

```python
cipher_text = "$"
```

---

### Step 6

Second iteration:

```python
letter = 'e'
```

Suppose:

```python
chars.index('e') = 30
```

and

```python
key[30] = '@'
```

Then:

```python
cipher_text = "$" + "@"
```

Result:

```python
cipher_text = "$@"
```

---

### Step 7

This continues for every character.

If:

```python
Hello
```

becomes

```python
$@#&!
```

then:

```python
cipher_text = "$@#&!"
```

Finally:

```python
print(cipher_text)
```

prints:

```text
$@#&!
```

---

# Visualizing the loop

Imagine a factory conveyor belt.

Message:

```text
HELLO
```

Characters move one by one:

```text
H → Encrypt → $
E → Encrypt → @
L → Encrypt → #
L → Encrypt → #
O → Encrypt → !
```

Output:

```text
$@##!
```

The `for` loop is the worker repeatedly picking the next letter from the belt.

---

# General syntax of a for loop

```python
for item in collection:
    do something
```

Examples:

### Loop through a string

```python
for letter in "CAT":
    print(letter)
```

Output:

```text
C
A
T
```

---

### Loop through a list

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

Output:

```text
apple
banana
mango
```

---

### Loop through numbers

```python
for i in range(5):
    print(i)
```

Output:

```text
0
1
2
3
4
```

---

# When should I use a for loop?

Use a `for` loop whenever you want to process **every item in a collection**.

Examples:

### 1. Every character in a string

```python
for letter in name:
```

---

### 2. Every item in a list

```python
for fruit in fruits:
```

---

### 3. Every file in a folder

```python
for file in files:
```

---

### 4. Every student in a class

```python
for student in students:
```

---

### 5. Repeat a task N times

```python
for i in range(10):
```

---

# Why not use a while loop here?

You could write:

```python
i = 0

while i < len(message):
    letter = message[i]
    i += 1
```

But this is longer and harder.

Since we simply want:

> "Take every character from the message"

Python's `for` loop is cleaner:

```python
for letter in message:
```

---

# A rule you'll use for years

Whenever you think:

> "I need to do the same thing to every item"

use a **for loop**.

Examples:

* Encrypt every character ✔
* Print every student ✔
* Sum every number ✔
* Check every file ✔
* Process every row in Excel ✔

That is the most common use of a `for` loop in Python.

For your encryption program, the loop is necessary because the message contains many characters, and each character must be encrypted one at a time before building the final encrypted text.
"""