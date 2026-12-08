# Evaluation answers (2026-12-07 21:50)

Router: 18/18 messages sent to the right module.

---

## 1. Explain

**Question:**

Explain what a function does.

**A good answer:** Explains def, parameters and return; example runs.

**Auto checks:** format ok · code ok · 6.7 s · gemini-3.5-flash-lite · 278 in / 189 out / 359 thinking tokens · $0.00145

**Answer:**

### Concept Explanation

Think of a function like a little machine or a recipe in your kitchen. You give it some ingredients (we call these **arguments** or inputs), it does a specific job, and sometimes it gives you back a finished result. Instead of writing the same code over and over again, you write it once inside a function and just reuse it whenever you need it!

### Code Example

```python
# 'def' tells Python we are making a new function
def say_hello(name):
    # This is the work the function does
    print("Hello, " + name + "!")

# Now we use (or "call") our function
say_hello("Alice")
say_hello("Bob")
```

### Practice Exercise

Try writing your own function called `say_goodbye` that takes a friend's name as input and prints a goodbye message to them!

---

## 2. Explain

**Question:**

What is the difference between a list and a dictionary?

**A good answer:** List = ordered by position/index, dict = key -> value; one example of each.

**Auto checks:** format ok · code ok · 10.1 s · gemini-3.5-flash-lite · 283 in / 237 out / 0 thinking tokens · $0.00068

**Answer:**

### Concept Explanation
Think of a list like a shopping list where items are kept in a specific order, and you find them by their number (like item 1, item 2). A dictionary is more like a real address book or a dictionary where you look up a word to find its meaning; instead of numbers, you use custom labels called "keys" to find your data. 

### Code Example
```python
# A list uses numbers (indexes) to keep things in order
my_fruits = ["apple", "banana", "cherry"]
print(my_fruits[0])  # This prints the first item: apple

# A dictionary uses custom labels (keys) instead of numbers
my_phonebook = {"Alice": "555-1234", "Bob": "555-5678"}
print(my_phonebook["Alice"])  # This prints Alice's number: 555-1234
```

### Practice Exercise
Try creating your own dictionary that stores your favorite animal and your favorite color as keys, with their values right next to them!

---

## 3. Explain

**Question:**

What does the % operator do?

**A good answer:** Remainder of a division (e.g. 7 % 3 == 1); mentions even/odd use.

**Auto checks:** format ok · code ok · 5.1 s · gemini-3.5-flash · 279 in / 212 out / 397 thinking tokens · $0.00590

**Answer:**

### Concept Explanation

The `%` symbol in Python is called the **modulo operator**. It divides two numbers and gives you only the **remainder** (what is left over). 

Imagine you have 7 cookies and want to share them equally among 3 friends. Each friend gets 2 cookies, and you have 1 cookie left over. The `%` operator gives you that 1 leftover cookie!

### Code Example

```python
# 7 divided by 3 is 2, with 1 left over
leftover = 7 % 3

# Print the remainder
print(leftover)  # This will print 1

# Check if 10 is an even number (even numbers have 0 remainder when divided by 2)
remainder = 10 % 2
print(remainder)  # This will print 0
```

### Practice Exercise

Write a small script using Python to find the remainder when you divide 15 by 4. Print the result to the screen!

---

## 4. Example

**Question:**

Show an example of a for loop.

**A good answer:** Runnable loop; the Output section matches what the code prints.

**Auto checks:** format ok · code ok · 3.0 s · gemini-3.5-flash-lite · 292 in / 209 out / 0 thinking tokens · $0.00061

**Answer:**

### Example
```python
# A list of our favorite fruits
fruits = ["apple", "banana", "cherry"]

# Loop through each fruit in the list
for fruit in fruits:
    # Print a friendly message for each fruit
    print("I like " + fruit)
```

### Output
```text
I like apple
I like banana
I like cherry
```

### Line by Line
1. `fruits = [...]` creates a list of words (strings) and stores it in a variable.
2. `for fruit in fruits:` starts a loop. It takes each item in the list one by one and temporarily calls it `fruit`.
3. `print(...)` runs once for every item in the list, using the current fruit's name.

### Try Changing This
Add a new fruit to the `fruits` list (like `"orange"`), and run the code again! You will see that the loop automatically prints a message for your new fruit, too.

---

## 5. Example

**Question:**

Show me how to use input() and convert it to a number.

**A good answer:** Uses int() or float() on input(); explains that input() returns a string.

**Auto checks:** format ok · code ok · 3.4 s · gemini-3.5-flash-lite · 298 in / 313 out / 0 thinking tokens · $0.00087

**Answer:**

### Example
```python
# Ask the user for their age and save it as text
user_input = input("How old are you? ")

# Convert the text into an integer (a whole number)
age = int(user_input)

# Add 5 to the age and print the result
future_age = age + 5
print("In 5 years, you will be", future_age)
```

### Output
```text
How old are you? 10
In 5 years, you will be 15
```
*(Note: "10" was typed by the user in this example).*

### Line by Line
1. `user_input = input("How old are you? ")`: This asks the question on the screen and saves whatever the user types as a string (text).
2. `age = int(user_input)`: The `int()` function takes the text and converts it into a number so we can do math with it.
3. `future_age = age + 5`: We add 5 to the user's number and save it in a new variable.
4. `print(...)`: This shows the final answer on the screen.

### Try Changing This
Change `5` in `future_age = age + 5` to `10`. When you run the code again and type your age, what do you think the final output will be? Give it a try!

---

## 6. Example

**Question:**

Show me an example of a while loop that counts down.

**A good answer:** Loop ends (no infinite loop); output listed correctly.

**Auto checks:** format ok · code ok · 6.9 s · gemini-3.5-flash-lite · 296 in / 298 out / 0 thinking tokens · $0.00083

**Answer:**

### Example
```python
# Start counting down from 3
countdown = 3

# Keep looping while countdown is greater than 0
while countdown > 0:
    print(countdown)  # Print the current number
    countdown = countdown - 1  # Subtract 1 from countdown

# Print blastoff when the loop finishes
print("Blast off!")
```

### Output
```text
3
2
1
Blast off!
```

### Line by Line
1. `countdown = 3`: We create a variable named `countdown` and give it a starting number of 3.
2. `while countdown > 0:`: This starts a `while` loop. It checks if `countdown` is bigger than 0. If it is, the code inside the loop runs.
3. `print(countdown)`: This shows the current number on the screen.
4. `countdown = countdown - 1`: This lowers the number by 1 so the loop gets closer to stopping. (Without this, the loop would run forever!)
5. `print("Blast off!")`: Once `countdown` is no longer greater than 0, the loop stops, and this final message prints out.

### Try Changing This
Try changing the starting number in the first line from `3` to `5` (`countdown = 5`). See what happens when you run the code again!

---

## 7. Debug

**Question:**

Why doesn't my code work?
```python
for i in range(3)
    print(i)
```

**A good answer:** Missing colon after range(3) on line 1 (SyntaxError).

**Auto checks:** format ok · code ok · 8.3 s · gemini-3.5-flash-lite · 328 in / 179 out / 0 thinking tokens · $0.00055

**Answer:**

### What's wrong
You are missing a colon (`:`) at the end of the `for` loop on the very first line.

### Why it happens
In Python, the `for` loop needs a colon at the end of the line to tell Python, "Get ready, the block of repeating code is starting next!" Without it, Python gets confused and shows a `SyntaxError`, which means the grammar or punctuation of the code is incorrect.

### Fixed code
```python
# Added a colon at the end of the for loop line
for i in range(3):
    print(i)
```

### Tip
Always remember to put a colon (`:`) at the end of lines that start a new block, like `for` loops, `while` loops, and `if` statements! You are doing great, keep going!

---

## 8. Debug

**Question:**

I get an error:
```python
age = input('Age? ')
print(age + 1)
```
TypeError: can only concatenate str (not "int") to str

**A good answer:** input() returns a str; fix with int(age).

**Auto checks:** format ok · code ok · 9.7 s · gemini-3.5-flash-lite · 341 in / 232 out / 0 thinking tokens · $0.00068

**Answer:**

### What's wrong
The error happens on the second line: `print(age + 1)`. You are trying to add a number (`1`) to text (`age`).

### Why it happens
When you use the `input()` function, Python always saves the answer as a **string** (text), even if you type a number. Think of it like letters glued together. Python gets confused when you try to add the number `1` to text because it doesn't know how to do math with words! That is what `TypeError: can only concatenate str (not "int") to str` means.

### Fixed code
```python
age = input('Age? ') # Asks the user for their age as text
age_number = int(age) # Changes the text into a whole number (integer)
print(age_number + 1) # Now Python can add 1 to the number!
```

### Tip
Whenever you get input from a user that you want to use for math, remember to wrap it in `int()` to turn it into a number first!

---

## 9. Debug

**Question:**

Why does this print the wrong total?
```python
numbers = [1, 2, 3]
total = 0
for n in numbers:
    total = n
print(total)
```

**A good answer:** Logic bug: total = n should be total += n (prints 3, should print 6).

**Auto checks:** format ok · code ok · 3.4 s · gemini-3.5-flash-lite · 347 in / 234 out / 0 thinking tokens · $0.00069

**Answer:**

### What's wrong
Your code prints `3` instead of the sum (`6`) because line 4 replaces the `total` with the current number instead of adding to it.

### Why it happens
The `=` sign means "assignment"—it overwrites the old value completely. Every time the loop runs, `total` forgets its old number and becomes just the single number `n`. By the end of the loop, `total` is left holding only the last number in the list, which is `3`.

### Fixed code
```python
numbers = [1, 2, 3]  # A list of numbers
total = 0  # Start our total at zero

for n in numbers:
    total = total + n  # Add the current number to the running total (changed this line)

print(total)  # Print the final sum, which is 6
```

### Tip
When you want to add to a running total, use `total = total + n` (or the shortcut `total += n`). This keeps the old value and adds the new one on top!

---

## 10. Exercise

**Question:**

Give me a problem about while loops.

**A good answer:** Beginner level, uses a while loop, has example output, NO solution given.

**Auto checks:** format ok · code no code · 2.7 s · gemini-3.5-flash · 314 in / 185 out / 337 thinking tokens · $0.00517

**Answer:**

### Exercise
Write a program that sets a secret number, like `7`. Ask the user to guess the number. Use a `while` loop to keep asking them for a guess until they get it right. Once they guess correctly, print a congratulations message!

### Example Input/Output
```text
Guess the number: 3
Wrong, try again!
Guess the number: 5
Wrong, try again!
Guess the number: 7
You got it!
```

### Hint
Use `input()` to get the user's guess, and don't forget to convert it to an integer using `int()`. You can use `!=` (which means "not equal to") in your `while` loop condition to keep looping as long as the guess is wrong.

Paste your code here when you're ready, and I'll give you feedback!

---

## 11. Exercise

**Question:**

Give me an exercise on dictionaries

**A good answer:** Beginner level, uses a dict, has example output, NO solution given.

**Auto checks:** format ok · code no code · 4.9 s · gemini-3.5-flash-lite · 312 in / 162 out / 0 thinking tokens · $0.00050

**Answer:**

### Exercise
Let's practice using dictionaries! Create a dictionary called `favorite_foods` that stores the names of three friends as keys (like "Alice") and their favorite food as values (like "Pizza"). Then, print out just one of those favorite foods using the friend's name as a key.

### Example Input/Output
If your friend is "Alice" and her favorite food is "Pizza", your program might print:
```text
Alice's favorite food is Pizza!
```

### Hint
Remember that dictionaries use curly braces `{}` and key-value pairs separated by colons `:`, like this: `my_dict = {"key": "value"}`.

Paste your code here when you're ready, and I'll give you feedback!

---

## 12. Exercise

**Question:**

I want to practice if/elif/else

**A good answer:** Beginner level, needs if/elif/else, has example output, NO solution given.

**Auto checks:** format ok · code no code · 4.6 s · gemini-3.5-flash-lite · 315 in / 176 out / 0 thinking tokens · $0.00053

**Answer:**

### Exercise
Let's practice using `if`, `elif`, and `else`! Write a program that asks the user for their current age. If the age is under 13, print that they are a child. If the age is between 13 and 19 (inclusive), print that they are a teenager. If the age is 20 or older, print that they are an adult.

### Example Input/Output
If the user enters `15`, the output should be:
```text
You are a teenager.
```

### Hint
Remember that `input()` gives you a string, so you will need to convert it to an integer using `int()` before you can check its value with `<` or `>=`.

Paste your code here when you're ready, and I'll give you feedback!

---

## 13. Feedback

**Question:**

```python
def count_evens(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count += 1
    return count
```

**A good answer:** Correct answer -> should say Correct and suggest a harder challenge.

**Auto checks:** format ok · code no code · 11.5 s · gemini-3.5-flash-lite · 560 in / 174 out / 293 thinking tokens · $0.00134

**Answer:**

### Result
✅ Correct! Your function successfully goes through the list and counts all the even numbers.

### What You Did Well
1. You created the function with the correct name and parameter.
2. You used a `for` loop to check every number in the list.
3. You used the modulo operator (`%`) correctly to check if a number is even.

### What to Improve
Your code is already fantastic and very clean! As a tiny tip, you could also do this in one line using a list comprehension and the `sum()` function, but your `for` loop approach is the easiest to read for beginners.

### Next Step
Try writing a new function called `get_evens` that takes a list of numbers and returns a *new list* containing only the even numbers, instead of just counting them!

---

## 14. Feedback

**Question:**

```python
def count_evens(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count += 1
        return count
```

**A good answer:** Bug: return is inside the loop -> 'Almost there', hint about indentation, no full solution.

**Auto checks:** format ok · code no code · 7.1 s · gemini-3.5-flash · 560 in / 218 out / 478 thinking tokens · $0.00710

**Answer:**

### Result
🟡 Almost there! Your function stops running after checking just the very first number in the list.

### What You Did Well
- You set up the function header and initial `count = 0` correctly.
- You used a `for` loop to look at each number in the list.
- Your check for even numbers (`n % 2 == 0`) and counting logic (`count += 1`) are spot on!

### What to Improve
- Check the indentation of your `return count` line. 
- Right now, `return count` is inside the `for` loop. The `return` keyword tells Python to stop the function **immediately**. So it returns a value during the first turn of the loop instead of waiting until all numbers are checked.

### Next Step
Try un-indenting (removing spaces in front of) the `return count` line so that it lines up with the `for` loop. This makes Python wait until the loop finishes before returning the final count. Give it another try!

---

## 15. Feedback

**Question:**

```python
def count_evens(numbers):
    for n in numbers:
        if n % 2 == 0:
            print(n)
```

**A good answer:** Prints evens instead of counting/returning -> 'Not yet', encouraging, hint only.

**Auto checks:** format ok · code no code · 9.8 s · gemini-3.5-flash-lite · 550 in / 223 out / 528 thinking tokens · $0.00204

**Answer:**

### Result
🟡 Almost there! Your loop and even-check are correct, but the function needs to count the even numbers and return the total instead of printing them.

### What You Did Well
1. You defined the function `count_evens` correctly with a list parameter.
2. You wrote a `for` loop to look at each number in the list.
3. You used the correct math trick (`n % 2 == 0`) to find out if a number is even!

### What to Improve
Right now, your code prints the numbers, but the exercise asks your function to *return* how many there are. Try creating a counting variable (like `count = 0`) before your loop starts. Inside your `if` statement, add to that counter, and then `return` the final count at the end of the function.

### Next Step
Try adding a variable to keep score (count) of the even numbers, update it inside your `if` statement, and use the `return` keyword to send the final total back.

