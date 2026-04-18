# OCR GCSE Computer Science — Past Paper Coding Answers

Answers to every coding question from the OCR GCSE Computer Science Paper 2 past papers for **2022, 2023 and 2024**.

---

## What's in this repo

| File | Description |
|---|---|
| `ocr_gcse_answers.py` | All coding answers in Python, with OCR pseudocode and explanations in comments |
| `202654-pseudocode-guide.pdf` | Official OCR pseudocode reference guide |
| `June 2022 QP - Paper 2 OCR Computer Science GCSE.pdf` | 2022 exam paper |
| `June 2023 QP - Paper 2 OCR Computer Science GCSE.pdf` | 2023 exam paper |
| `June 2024 QP - Paper 2 OCR Computer Science GCSE.pdf` | 2024 exam paper |

---

## How to use the Python file

Open `ocr_gcse_answers.py` in any Python editor (IDLE, Thonny, VS Code).

Each question has:
- The **question** written out as a comment at the top
- **OCR pseudocode** — this is what you would write in the exam
- **Working Python code** — the same answer in Python that you can actually run
- **Comments on every line** explaining what it does and why

To run a function, find it in the file and remove the `#` from the call at the bottom of that section. For example:

```python
# q2022_4c()   →   q2022_4c()
```

---

## Questions covered

### June 2022
| Question | Topic | Marks |
|---|---|---|
| Q1(b) | Increment a variable by one | 1 |
| Q4(c) | Input n numbers, calculate total & average | 6 |
| Q5(b)(i) | Check a hotel booking is valid (names, room type, nights) | 5 |
| Q5(c)(i) | Function `newPrice(nights, room)` | 4 |
| Q5(c)(ii) | Call `newPrice()` for Premium room, 5 nights | 3 |
| Q5(e) | Car park charges loop (electric/non-electric) | 6 |

### June 2023
| Question | Topic | Marks |
|---|---|---|
| Q1(b) | Add two variables and store the result | 1 |
| Q5(c) | Addition quiz game with random numbers | 6 |
| Q6(b) | Alarm system — check sensors, call `SoundAlarm()` | 4 |
| Q6(e) | Procedure `SaveLogs(data, filename)` — write to file | 6 |
| Q6(f)(ii) | Search a 2D array, total sensor seconds for a date | 6 |

### June 2024
| Question | Topic | Marks |
|---|---|---|
| Q6(b) | Concatenate two strings | 3 |
| Q8(b) | Function `moveCharacter(direction, position)` — keeps character inside the screen | 6 |
| Q9(a)(ii) | Linear search function on an array | 4 |
| Q9(c)(i) | Validate a high jump height (range check) | 4 |
| Q9(f) | Find the winning team from repeated input | 6 |

---

## OCR Pseudocode quick reference

```
Variables:      x = 5          name = "Bob"
Input:          x = input("prompt")
Output:         print("hello")
Casting:        int("3")   str(3)   float("3.14")

Count loop:     for i = 0 to 7
                    ...
                next i

While loop:     while condition
                    ...
                endwhile

Do-until:       do
                    ...
                until condition

If/else:        if ... then
                    ...
                elseif ... then
                    ...
                else
                    ...
                endif

Function:       function name(param)
                    return value
                endfunction

Procedure:      procedure name(param)
                    ...
                endprocedure

Array:          array names[5]
                names[0] = "Ali"

2D Array:       array board[8,8]
                board[0,0] = "rook"

String length:  name.length
Substring:      name.subString(start, numChars)

File read:      f = openRead("file.txt")
                x = f.readLine()
                f.close()

File write:     f = openWrite("file.txt")
                f.writeLine(data)
                f.close()

Arithmetic:     +  -  *  /  MOD  DIV  ^
Comparison:     ==  !=  <  <=  >  >=
Logical:        AND   OR   NOT
Comment:        // this is a comment
```

---

## Requirements

Python 3 — no extra libraries needed (only the built-in `random` module is used).
