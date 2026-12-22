"""Runs every program in the SPIM simulator and checks its output.

Usage: python tests/run_tests.py          (needs spim: apt install spim)

Some programs do not print anything: they leave the result in a register. To
check them, a temporary copy prints that register just before the program ends.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent.parent

# (program, input from the keyboard, text that the output must end with)
PRINTING = [
    ("lcm_simple.s", "", "12"),
    ("bcd_adder_interactive.s", "12829516\n39490678\n", "A + B = 52320194"),
    ("bcd_adder_interactive.s", "0\n0\n", "A + B = 0"),
    ("bcd_adder_interactive.s", "99999999\n1\n", "A + B = 0 (overflow: result does not fit in 8 digits)"),
    ("string_cipher.s", "", "Encrypted string : Hola Mundo *sto *s Una Pru*ba\nSubstitutions    : 3"),
    ("string_cipher_interactive.s", "hello world\nl\n#\n", "Encrypted string : He##o Wor#d\nSubstitutions    : 3"),
    ("sum_memory.s", "7\n-10\n", "El valor de A+B es = -3"),
    ("vector_conditional_sum.s", "1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n", "Suma: 23"),
    # 200 does not fit in one byte, so the program asks for that element again
    ("vector_conditional_sum.s", "200\n5\n1\n1\n1\n1\n1\n1\n1\n1\n1\n", "Suma: 5"),
]

# (program, register with the result, expected value)
REGISTERS = [
    ("gcd_simple.s", "$t0", 6),
    ("bcd_adder.s", "$s3", 0x52320194),
    ("bcd_adder.s", "$s4", 0),  # overflow
    ("filter_positive_even_simple.s", "$t3", 40),
]

# Known bugs, explained in the README: the correct output that they do not give yet
KNOWN_BUGS = [
    ("gcd_subroutine_keyboard.s", "48\n18\n", "The GCD is: 6"),
    ("lcm_subroutine_keyboard.s", "4\n6\n", "The LCM is: 12"),
    ("filter_positive_even_subroutine_keyboard.s", "4\n4\n-2\n7\n10\n", "Filtered array: 4 10"),
]


def run(source, keyboard=""):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "program.s"
        path.write_text(source)
        result = subprocess.run(
            ["spim", "-file", str(path)], input=keyboard, capture_output=True, text=True, timeout=20
        )
    output = result.stdout.split("exceptions.s\n", 1)[-1] + result.stderr
    return "\n".join(line.rstrip() for line in output.strip().splitlines())


def read(name):
    return (ROOT / name).read_text()


def print_register_before_the_end(source, register):
    ending = r"li\s+\$v0,\s*10[^\n]*\n\s*syscall"
    show = f"move $a0, {register}\nli $v0, 1\nsyscall\nli $v0, 10\nsyscall"
    changed, count = re.subn(ending, lambda _: show, source)
    assert count == 1, "the program must have one ending"
    return changed


def main():
    failures = 0

    def check(name, passed, output):
        nonlocal failures
        print(("ok    " if passed else "FAIL  ") + name)
        if not passed:
            failures += 1
            print("      got: " + output[-200:].replace("\n", "\n           "))

    for name, keyboard, expected in PRINTING:
        output = run(read(name), keyboard)
        check(name, output.endswith(expected) and "Exception" not in output, output)

    for name, register, expected in REGISTERS:
        output = run(print_register_before_the_end(read(name), register))
        check(f"{name} ({register})", output == str(expected), output)

    output = run(read("tests/matrix_main.s") + read("matrix_selection_sort.s"))
    check("matrix_selection_sort.s", output == "3 2 1 -5\n7 4 4 0\n9 8 7 6", output)

    for name, keyboard, expected in KNOWN_BUGS:
        output = run(read(name), keyboard)
        if output.endswith(expected):
            check(f"{name}: it is fixed! Move it to PRINTING and update the README", False, output)
        else:
            print("bug   " + name)

    print(f"{failures} failures, {len(KNOWN_BUGS)} known bugs")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
