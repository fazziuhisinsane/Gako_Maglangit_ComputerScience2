# GradeScope — Testing Documentation

## Testing Results

| Test No. | Feature | Test Input / Action | Expected Result | Status |
|---|---|---|---|---|
| 1 | Student Search | Enter a valid student name | Correct student information is displayed | PASS |
| 2 | Student Search | Enter a valid student ID | Correct student information is displayed | PASS |
| 3 | Student Search | Enter a nonexistent name | Student not found message is displayed | PASS |
| 4 | Student Search | Submit blank input | Search cannot be empty message is displayed | PASS |
| 5 | GWA Calculator | Enter a valid student name or ID | Correct student's GWA is calculated and displayed | PASS |
| 6 | GWA Calculator | Submit blank input | Search cannot be empty message is displayed | PASS |
| 7 | Academic Ranking | Select Academic Ranking | Students are ranked from lowest to highest GWA | PASS |
| 8 | Honors Screening | Select Honors Screening | Students with GWA of 1.50 or better are displayed | PASS |
| 9 | Subject Analyzer | Select Subject Analyzer | Subject averages and performance results are displayed | PASS |
| 10 | Section Analyzer | Select Section Analyzer | Section averages and best-performing section are displayed | PASS |
| 11 | Main Menu | Enter an invalid number | Invalid choice message is displayed | PASS |
| 12 | Main Menu | Enter letters instead of a number | Invalid choice message is displayed | PASS |
| 13 | Exit | Select Exit | Thank-you message is displayed and program terminates | PASS |

## Conclusion

All tested features of GradeScope functioned as expected. The program successfully loads student records, processes academic data, handles basic invalid inputs, and provides academic analysis through its menu-driven interface.