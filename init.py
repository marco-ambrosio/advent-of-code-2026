from pathlib import Path

for i in range(1,25):
    day_folder = Path(f'day{i:02}')
    day_folder.mkdir(exist_ok=True)

    test_input_file = day_folder / 'test_input.txt'
    input_file = day_folder / 'input.txt'
    solution_file = day_folder / 'solution.py'

    for file in (test_input_file, input_file, solution_file):
        if not file.exists():
            file.touch()