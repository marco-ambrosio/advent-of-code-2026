import re
from functools import partial
from collections.abc import Callable

type ButtonAction = Callable[[str], str]
type Cache = dict[tuple[str, ...], str]

input_file = "day05/input.txt"
# input_file = "day05/test_input.txt"

with open(input_file) as f:
    line = f.read()
    line = line.strip()
    buttons = line.split(" ")


def append_A(display: str, a: str) -> str:
    if display == "0":
        return str(a)
    else:
        return display + str(a)


def multiply_by_A(display: str, a: str) -> str:
    return str(int(display) * int(a))


def divide_by_A(display: str, a: str) -> str:
    return str(int(display) // int(a))


def replace_AB(display: str, a: str, b: str) -> str:
    return display.replace(a, b)


def to_oct(display: str) -> str:
    return f"{int(display):o}"


def backspace(display: str) -> str:
    if len(display) == 1:
        return "0"
    return display[:-1]


def do_nothing(display: str) -> str:
    return display


def get_button_fn(btn: str) -> ButtonAction:
    if a := re.match(r"\[(\d{1})\]", btn):
        print(btn, f"appends {a.group(1)} to the displayed value")
        return partial(append_A, a=a.group(1))
    if a := re.match(r"\[\*(\d{1})\]", btn):
        print(btn, f"multiplies the displayed value by {a.group(1)}.")
        return partial(multiply_by_A, a=a.group(1))
    if a := re.match(r"\[\/(\d{1})\]", btn):
        print(btn, f"divides the displayed value by {a.group(1)}, rounded down")
        return partial(divide_by_A, a=a.group(1))
    if a := re.match(r"\[(\d{1})->(\d{1})\]", btn):
        print(btn, f"replaces all instances of {a.group(1)} in the displayed value with {a.group(2)}.")
        return partial(replace_AB, a=a.group(1), b=a.group(2))
    if a := re.match(r"\[oct\]", btn):
        print(btn, "replaces the displayed value with the digits of its octal representation.")
        return to_oct
    if a := re.match(r"\[bksp\]", btn):
        print(btn, "removes the rightmost digit of the displayed value.")
        return backspace
    return do_nothing


btn_fn_map: dict[str, ButtonAction] = {}
for btn in buttons:
    btn_fn_map[btn] = get_button_fn(btn)

numbers: set[int] = set()
candidate_numbers: set[tuple[str, int]] = {("0", 0)}
while candidate_numbers:
    disp, pressed_btns = candidate_numbers.pop()
    pressed_btns += 1
    for btn in buttons:
        new_number = btn_fn_map[btn](disp)
        if pressed_btns <= 3 and not (int(new_number) in numbers):
            numbers.add(int(new_number))
            candidate_numbers.add((new_number, pressed_btns))

print("Part 1, result: ", sum(numbers))

numbers: set[int] = set()
candidate_numbers: set[tuple[str, int]] = {("0", 0)}
while candidate_numbers:
    disp, pressed_btns = candidate_numbers.pop()
    pressed_btns += 1
    for btn in buttons:
        new_number = btn_fn_map[btn](disp)
        if len(new_number) <= 4 and not (int(new_number) in numbers):
            numbers.add(int(new_number))
            candidate_numbers.add((new_number, pressed_btns))

print("Part 2, result: ", sum(numbers))