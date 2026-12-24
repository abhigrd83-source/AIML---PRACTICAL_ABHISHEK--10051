# AIML Practical Experiments

**Student:** Abhishek Kumar  
**Roll No.:** RU-25-10051  
**Subject:** Artificial Intelligence and Machine Learning

This repository contains all 30 practical experiments arranged unit-wise according to the supplied practical syllabus.

## Structure

- `Unit_1/` — Experiments 1–6 (Visual Prolog / SWI-Prolog)
- `Unit_2/` — Experiments 7–12 (SWI-Prolog)
- `Unit_3/` — Experiments 13–18 (Python)
- `Unit_4/` — Experiments 19–24 (Python)
- `Unit_5/` — Experiments 25–30 (Python)

Each practical has one source-code file named with its practical number and practical title. Its syllabus description is written as a comment/docstring at the top, and its sample output is included as comments at the bottom of the same code file.

## Requirements

- Python 3
- SWI-Prolog for `.pl` files
- NumPy for Experiment 26

Install NumPy using:

```bash
python -m pip install numpy
```

## Running the programs

Python:

```bash
python Experiment_13.py
```

SWI-Prolog:

```prolog
swipl
?- [experiment_file].
```

Then run the example query written in the comment at the bottom of the relevant Prolog file.

## Note

The output text files show sample runs. Prolog programs are predicate-based, so their sample queries should be entered in the SWI-Prolog console after loading the relevant file. Experiment 10 is explicitly a simplified, deterministic simulated-annealing-style demonstration and does not implement random acceptance of worse states.


## Code file comments
At the beginning of every practical source file, the comments/docstring include the practical number, the exact **Title / Sub Topic** from the syllabus, and its description. Sample output is kept as comments at the end of the source file.
