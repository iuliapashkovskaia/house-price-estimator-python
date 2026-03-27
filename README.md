# House Price Estimator

A Python application that estimates property prices based on multiple factors such as size, number of bedrooms, location, and property condition.

## Project Overview

This project reads property data from a CSV file selected by the user and calculates an estimated price for each property.

The pricing model takes into account several factors including size, number of bedrooms, distance from the city, and property condition.

## Features

- Load data from CSV file using file dialog
- Process multiple property records
- Calculate price based on defined rules
- Classify property condition (New, Old, Renovated)
- Display results for each property

## Technologies Used

- Python
- tkinter (file dialog)
- CSV file processing

## Program Logic

1. User selects a CSV file
2. File is read line by line
3. Each property is parsed into variables
4. Property condition is determined based on age
5. Price is calculated using formula
6. Result is printed


## What I Learned
Working with file input using tkinter
Reading and processing CSV data
Writing reusable functions
Applying calculation logic to real-world data
Structuring Python programs

## Future Improvements
Add GUI interface for results
Improve pricing model accuracy
Add error handling for invalid data
Export results to a new file

## How to Run

Run the script:

```bash
python main.py