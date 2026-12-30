# Data Health Score

A small Python program that checks the quality of a CSV file.

## What it does
- Counts missing cells
- Counts duplicate rows
- Gives a simple health score out of 100

## How the score works
Score = 100 - (% of missing cells) - (% of duplicate rows)

This is a simple rule for learning, not an industry standard.

## How to run
    pip install pandas
    python score.py

## Example output
    Missing cells: 1
    Duplicate rows: 1
    Health score: 66.7

## What I learned
Reading CSV files with pandas and finding missing and duplicate data.
