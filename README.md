# Student Grade Book with Classes

A Python-based Student Grade Book application built using Object-Oriented Programming. It manages students, courses and marks, calculates averages and grades, and stores data using JSON.

**Built for:** Workora Python Development Internship – Task 3

![Student Grade Book Report](screenshot.png)

## What It Does

- Manages students and courses using Python classes.
- Adds and updates student marks.
- Calculates individual student and course averages.
- Assigns grades from A+ to F using a grading table.
- Validates marks and rejects invalid inputs.
- Saves and loads grade book data using JSON.
- Generates student report cards and class summaries.
- Includes automated unit tests using unittest.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- unittest

## How to Run

1. Install Python 3.10 or newer.
2. Open the project folder in VS Code.
3. Run the complete class report:

   ```bash
   python report.py data/class-bsc-cs-sem3.json
   ```

4. View an individual student report:

   ```bash
   python report.py data/class-bsc-cs-sem3.json --student R07
   ```

5. Add or update a student's mark:

   ```bash
   python report.py data/class-bsc-cs-sem3.json --add R07 DB 64
   ```

6. Run unit tests:

   ```bash
   python -m unittest -v
   ```

7. Run the project checker:

   ```bash
   python check.py
   ```

## Project Classes

**1. Student Class**
- Stores student roll number, name and marks.
- Adds and updates marks.
- Calculates the student's average and grade.
- Converts student information into a dictionary and loads it back.

**2. Course Class**
- Stores course code, title and enrolled students.
- Enrols students while preventing duplicate enrolments.
- Records marks for enrolled students.
- Calculates the course average.

**3. GradeBook Class**
- Manages all students and courses.
- Prevents duplicate student roll numbers and course codes.
- Converts grade book data into dictionaries.
- Saves and loads the complete grade book using JSON.

## Grading Table

| Minimum Average | Grade | Description |
|---:|:---:|---|
| 90 | A+ | Outstanding |
| 80 | A | Excellent |
| 70 | B | Very good |
| 60 | C | Good |
| 50 | D | Fair |
| 40 | E | Pass |
| 0 | F | Not yet passed |

## Testing

The project includes 10 unit tests covering:

- Grade calculation and grade boundaries.
- Adding and updating student marks.
- Calculating student averages.
- Course enrolment and course averages.
- Invalid marks and invalid averages.
- Students without marks.
- Saving and loading grade book data.
- Invalid marks in JSON files.

**Testing results:**
- Unit tests: 10 passed.
- Project checker: 13 out of 13 checks passed.
- Manual testing: Verified student reports, mark updates, invalid marks and unenrolled student handling.

### Unit Test Screenshot

![Unit Test Results](screenshot-tests.png)

## What I Learned

Through this project, I improved my understanding of Object-Oriented Programming and learned how to work with Python classes and objects. I also gained practical experience in JSON file handling, input validation and writing unit tests. This project helped me understand how to organize Python code into reusable and manageable components.