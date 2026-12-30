# Transportation Planning Course Project

## From Trip Generation to Mode Choice

This repository contains an open educational project designed for the
Transportation Planning course at the University of Tehran, under the
supervision of Dr. Navid Khademi.

The project was developed for approximately 15 M.Sc. students and guides
them through three core stages of travel demand modeling using a newly
generated 60-zone dataset and 1,670 mode choice observations.

![Project workflow](docs/project_workflow.png)

## Instructional Video

[Watch the project walkthrough on Google Drive](https://drive.google.com/file/d/1t2wA89L54UtH4m4lyW0ySJAeAhp0D7rg/view?usp=sharing)

## Project Workflow

1. **Trip Generation and Attraction** — regression modeling in IBM SPSS,
   including multicollinearity checks (VIF) and model comparison.
2. **Trip Distribution** — Furness (iterative proportional fitting)
   method for the Work and Shop matrices, implemented with live formulas
   in Microsoft Excel.
3. **Mode Choice** — multinomial logit modeling in Python (Biogeme),
   evaluated by coefficient signs, t-statistics, and rho-squared.

## Repository Contents

- `data/DATA.xlsx` — 60-zone dataset and mode choice observations
- `docs/Instruction.pdf` — project instruction
- `docs/project_workflow.png` — project workflow diagram
- `src/mode_choice_biogeme.py` — Python/Biogeme sample code
- `requirements.txt` — Python dependencies for the sample code

## Dataset Structure

- 60 traffic analysis zones
- Work, Shop, and Non-Home-Based trip matrices
- Zonal socioeconomic variables
- 1,670 individual mode choice observations

The workbook contains five sheets: `Work`, `Shop`, `NHB`, `Variables`, and
`Mode Choice`.

## Running the Sample Code

```bash
pip install -r requirements.txt
python src/mode_choice_biogeme.py
```

## Tools

IBM SPSS · Microsoft Excel · Python · pandas · Biogeme

## Availability

The instructional video, dataset, assignment instruction, and sample code
are publicly available for academic and teaching use.

## Citation

Bagheri, A. (2026). *Transportation Planning Course Project: From Trip
Generation to Mode Choice*. University of Tehran. Supervised by
Dr. Navid Khademi.

## Author

**Ali Bagheri** — M.Sc. Student in Transportation Engineering,
University of Tehran
