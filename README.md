# Smart AI Quiz Generator

## Overview

Smart AI Quiz Generator is a Python-based interactive quiz application developed as part of an internship mini project. The application allows users to answer quiz questions, validates responses, calculates scores, and displays results instantly.

The project is designed to simulate the behavior of a simple AI-based quiz assistant through terminal interaction. It includes advanced features such as difficulty levels, timers, multiple-choice questions, leaderboard ranking, random question generation, colored terminal output, and score storage.

The main goal of this project is to demonstrate Python programming concepts including file handling, functions, loops, conditional statements, modular programming, and user interaction.


## Features

- Interactive terminal-based quiz system
- Multiple Choice Questions (MCQs)
- Difficulty Levels (Easy, Medium, Hard)
- Randomized Questions
- Timer-Based Question Handling
- Colored Terminal Output
- Automatic Score Calculation
- Leaderboard System
- Performance Analysis
- Score Storage using File Handling
- User-Friendly Interface


## Technologies Used

- Python
- Colorama Library
- File Handling
- Random Module
- Time Module


## Project Structure

AI_Quiz_Generator/
│
|-quiz.py
|-questions.txt
|-scores.txt
|- README.md


## How the Project Works

1. The user starts the application.
2. The system displays a welcome message.
3. The user enters their name and selects a difficulty level.
4. Questions are loaded randomly from the question bank.
5. Each question is displayed with multiple-choice options.
6. The user selects an answer within the given time limit.
7. The system validates the answer and updates the score.
8. After all questions are completed, the final result is displayed.
9. The score is stored in a text file.
10. The leaderboard is displayed based on highest scores.

## Installation Steps

### Step 1: Install Python

Download and install Python from:

https://www.python.org/

### Step 2: Install Required Library

Open terminal or command prompt and run:

pip install colorama


### Step 3: Run the Project

Navigate to the project folder and run:

python quiz.py


## Sample Output

WELCOME TO AI QUIZ GENERATOR

Enter your name: Vidhya

Select Difficulty:
1. Easy
2. Medium
3. Hard

Question 1:
What is Python?

A. Browser
B. Programming Language
C. Database
D. Operating System

Enter option: B

Correct Answer!

Final Score: 8/10
Performance: Excellent


## Learning Outcomes

Through this project, the following concepts were learned and implemented:

- Python programming fundamentals
- File handling operations
- Data storage and retrieval
- Function-based programming
- User input handling
- Conditional logic
- Randomization techniques
- Timer implementation
- Leaderboard management


## Future Enhancements

The project can be improved further by adding:

- Graphical User Interface (GUI)
- Database Integration
- AI-generated Questions
- Voice Assistant Support
- Online Multiplayer Quiz
- Web-Based Frontend
- User Login System

## Conclusion

Smart AI Quiz Generator is an interactive and user-friendly Python application that demonstrates practical implementation of core programming concepts. The project successfully combines quiz functionality with advanced features like timers, leaderboard ranking, random questions, and colored output to provide a better user experience.

This project helped improve problem-solving skills, logical thinking, and understanding of Python application development.