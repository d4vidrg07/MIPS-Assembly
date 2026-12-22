# MIPS Assembly

MIPS32 assembly programs written during my Computer Engineering degree at ULPGC (University of Las Palmas de Gran Canaria). They run in the SPIM simulator, and a script checks every program there.

They show register management, memory access, the stack frame convention and subroutine calls. Several programs avoid the division instructions on purpose: the remainder is computed by repeated subtraction.

## Programs

Many programs come in two versions: a **simple** one with hard-coded data, and an **interactive** one that reads from the keyboard and uses reusable subroutines.

| Topic | Files |
|---|---|
| Greatest common divisor (Euclid) | `gcd_simple.s`, `gcd_subroutine_keyboard.s` |
| Least common multiple | `lcm_simple.s`, `lcm_subroutine_keyboard.s` |
| Packed BCD addition (8 digits, with carry correction and overflow detection) | `bcd_adder.s`, `bcd_adder_interactive.s` |
| Filter the positive even numbers of an array and sum them | `filter_positive_even_simple.s`, `filter_positive_even_subroutine_keyboard.s` |
| Word-capitalizing string cipher with letter substitution | `string_cipher.s`, `string_cipher_interactive.s` |
| Selection sort of a matrix using nested subroutines and stack frames | `matrix_selection_sort.s` |
| Conditional sum of a vector read from the keyboard | `vector_conditional_sum.s` |
| Reading two values and storing them with their sum at a fixed memory address | `sum_memory.s` |

## Examples

Real output of SPIM 8.0. The input is written after each question.

`bcd_adder_interactive.s`:

    Enter first number A (0-99999999): 12829516
    Enter second number B (0-99999999): 39490678

    A + B = 52320194

With `99999999` and `1` it answers `A + B = 0 (overflow: result does not fit in 8 digits)`.

`string_cipher_interactive.s`:

    Enter the string (lowercase letters and spaces only): hello world
    Enter the letter to search for: l
    Enter the substitute character: #

    Encrypted string : He##o Wor#d
    Substitutions    : 3

`vector_conditional_sum.s` reads 10 numbers and adds the multiples of 3 and the fives. With the numbers from 1 to 10:

    Suma: 23

`matrix_selection_sort.s` sorts a row of a matrix from the largest to the smallest number:

    3 1 2 -5   →   3 2 1 -5
    0 7 4 4    →   7 4 4 0

`gcd_simple.s` and `bcd_adder.s` do not print anything: they leave the result in a register (`$t0 = 6`, the GCD of 48 and 18) or in memory (`sum = 0x52320194`).

## Running

    sudo apt install spim
    spim -file bcd_adder_interactive.s

`matrix_selection_sort.s` only has the sorting subroutines. The main program of the course is not published here, so [`tests/matrix_main.s`](tests/matrix_main.s) calls them instead.

To check every program:

    python3 tests/run_tests.py

GitHub Actions runs the same script on every pull request.

## Known issues

These are bugs in my programs, found by the tests:

- `gcd_subroutine_keyboard.s` and `lcm_subroutine_keyboard.s` always print 4. The subroutine returns the right result in `$v0`, but printing the message overwrites that register before the number is shown.
- `filter_positive_even_subroutine_keyboard.s` gives a sum of 0. The arrays come after text in memory and are not aligned to 4 bytes, so every access to them fails.

The tests and the CI setup were prepared with the help of AI.
