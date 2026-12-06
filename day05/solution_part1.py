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
buttons.append("")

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


print(buttons)
btn_fn_map: dict[str, ButtonAction] = {}
for btn in buttons:
    btn_fn_map[btn] = get_button_fn(btn)

# cache dictionary (display, btn1, btn2, btn3) -> display
cache: Cache = {}

cache_hits: int = 0

def get_output_recursive(
    display: str,
    sequence: list[str],
    btn_fn_map: dict[str, ButtonAction] = btn_fn_map,
    cache: Cache = cache,
) -> str:
    global cache_hits
    # if full sequence matches, return the cached result
    cached = cache.get((display, *sequence))
    if cached is not None:
        cache_hits += 1
        return cached

    if len(sequence) == 1:
        res = btn_fn_map[sequence[0]](display)
        cache[(display, *sequence)] = res
        return res

    partial_res = get_output_recursive(display, sequence[:-1])
    res = btn_fn_map[sequence[-1]](partial_res)
    cache[(display, *sequence)] = res
    return res

numbers: set[int] = set()
i = 0
for btn1 in buttons:
    for btn2 in buttons:
        for btn3 in buttons:
            res = get_output_recursive("0", [btn1, btn2, btn3])
            numbers.add(int(res))
            i += 1

print("Part 1, result: ", sum(numbers))
print(f"Nerdy stats: {len(cache)=}, {cache_hits=}, {i=}")

        