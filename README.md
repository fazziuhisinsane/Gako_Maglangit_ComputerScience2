# GradeScope — Student Academic Performance Analyzer

## Project Description
GradeScope is a Python-based student academic performance analyzer that uses JSON data to calculate, organize, and evaluate students' academic performance. It helps users search for student records, calculate General Weighted Averages (GWA), rank students, screen for honors, analyze subjects, and compare sections.

## Problem Statement
Checking, organizing, and analyzing the academic performance of multiple students can be time-consuming when done manually. GradeScope aims to simplify this process by automating grade calculations and organizing academic information through a menu-driven Python program.

## Objectives
1. To automate the calculation of students' General Weighted Averages (GWA).
2. To organize and analyze student performance based on grades, subjects, and sections.
3. To provide an efficient way to search, rank, and identify students who qualify for honors.

## Features
1. **Student Search** – Search for students using their student ID or name.
2. **GWA Calculator** – Calculate the average grade of a student's subjects.
3. **Academic Ranking** – Rank students based on their GWA.
4. **Honors Screening** – Identify students with a GWA of 1.50 or better.
5. **Subject Analyzer** – Calculate subject averages and identify the best-performing and lowest-performing subjects.
6. **Section Analyzer** – Compare sections based on their average GWA.

## Inputs
- Student ID or name
- Menu choice
- Student grades stored in `data/students.json`

## Outputs
- Student information
- Individual GWA
- Academic rankings
- List of honors-qualified students
- Subject averages and subject performance analysis
- Section averages and best-performing section
- Error messages for invalid inputs

## Data Source
The program uses the JSON dataset `data/students.json`, which contains student records, sections, and grades for different subjects.

## Logic and Algorithm
GradeScope loads student records from a JSON file and displays a menu of available functions. The user selects an option, and the program performs the corresponding operation. After completing the operation, the program returns to the main menu until the user chooses to exit.

## Pseudocode
The detailed pseudocode is available in `docs/pseudocode.md`.

## Flowchart
The main program flowchart was created using Flowgorithm to represent the program's menu, decisions, functions, and exit process.

## Programming Language and Tools
- Python
- JSON
- Visual Studio Code
- Flowgorithm
- GitHub

## Project Repository
GitHub Repository: https://github.com/fazziuhisinsane/Gako_Maglangit_ComputerScience2