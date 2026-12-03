# APP Assignment – Python Programs

This folder contains **65 independent Python programs**, one `.py` file for each numbered question in the supplied 51-page APP Assignment PDF.

## Folder structure

- `01_...py` through `65_...py` – separate solutions; each file can be run independently.
- `requirements.txt` – external dependency list.
- `README.md` – run instructions and notes.

## Requirements

- Python 3.9 or later
- NumPy is required only for Question 60.

Install the dependency:

```bash
python -m pip install -r requirements.txt
```

## Run a program

Open a terminal in this folder and run the required file. For example:

```bash
python 01_single_number.py
python 04_decode_ways_patterns.py
python 60_numpy_sensor_insert.py
```

Most programs accept input in the terminal. A few class/tree/graph examples use the sample data from the assignment so that the data structures are easy to understand and run.

## Important assignment notes

1. Each question is kept in its own file; no program depends on another program.
2. Question 32 uses **zero-based bit indexing**, which matches the examples: `k = 1` toggles the least-significant bit.
3. Question 61 does not provide numeric interest rates in the PDF. The program therefore uses clearly editable **illustrative sample rates** in the `rates` dictionary. Replace them with rates supplied by your instructor if applicable.
4. Question 63 includes `breakpoint()` to demonstrate debugging. Run it normally or with `python -m pdb 63_debugging_coin_toss_game.py`; enter `c` at the debugger prompt to continue.
5. Question 57's PDF title is “Student Performance Analyzer” but does not give a complete detailed input schema. This implementation accepts student names and marks and reports class average, highest scorer, and pass count.
6. Question 64 does not prescribe exact printer specifications, so three representative printer objects are created.

## GitHub upload

Create an empty repository on GitHub first (do not initialize it with a README if you plan to use the commands below). Then, from this folder, run:

```bash
git init
git add .
git commit -m "Add APP assignment Python solutions"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Replace `YOUR_USERNAME` and `YOUR_REPOSITORY` with your GitHub username and repository name. If `origin` already exists, use:

```bash
git remote set-url origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```
