#!/usr/bin/env python3
"""
QUICK START GUIDE - Dataset Management and Analysis System

This script provides a quick-start tutorial for the system.
Run this file to understand the basic usage patterns.
"""

import os
import sys


def print_section(title):
    """Print a formatted section header."""
    print(f"\n{'=' * 70}")
    print(f"{title.center(70)}")
    print(f"{'=' * 70}\n")


def main():
    """Display quick start guide."""
    
    print_section("DATASET MANAGEMENT AND ANALYSIS SYSTEM - QUICK START")
    
    # Section 1: Overview
    print("""
📌 WHAT IS THIS SYSTEM?

This is a production-ready Python application that helps you:
  ✓ Load numerical data from CSV/text files
  ✓ Calculate key statistics (sum, average, min, max)
  ✓ Process and analyze categorical data
  ✓ Evaluate performance against thresholds
  ✓ Generate comprehensive analysis reports
""")
    
    # Section 2: Installation
    print_section("1. INSTALLATION")
    print("""
✓ NO external dependencies required!
✓ Works with Python 3.7+
✓ Only uses standard library (csv, os, sys)

To set up:
  1. Ensure Python is installed
  2. No additional packages needed
  3. Ready to use immediately!
""")
    
    # Section 3: Quick Start
    print_section("2. RUNNING THE APPLICATION")
    print("""
The easiest way to run the system:

    python dataset_analyzer.py

This will:
  1. Load sample data from data/numerical_data.csv
  2. Load categories from data/categories.txt
  3. Calculate all statistics
  4. Display results in the console
  5. Generate a report file: output/analysis_report.txt
""")
    
    # Section 4: Project Structure
    print_section("3. PROJECT STRUCTURE")
    print("""
Dataset_Management_Analysis_System/
│
├── dataset_analyzer.py          ← Main application (run this!)
├── examples.py                  ← Advanced usage examples
├── test_runner.py               ← Test and verify system
├── README.md                    ← Full documentation
│
├── data/                        ← Your data files go here
│   ├── numerical_data.csv       ← Sample numerical data
│   └── categories.txt           ← Sample categories
│
└── output/                      ← Generated reports
    └── analysis_report.txt      ← Analysis results (auto-generated)
""")
    
    # Section 5: Key Features
    print_section("4. KEY FEATURES")
    print("""
✨ STATISTICAL FUNCTIONS:
  • calculate_total(data)        → Sum of all values
  • calculate_average(data)      → Mean value
  • calculate_minimum(data)      → Smallest value
  • calculate_maximum(data)      → Largest value

📊 DATASET CLASS (Object-Oriented):
  • DataSet.load_data()          → Load numerical data
  • DataSet.load_categories()    → Load categorical data
  • DataSet.calculate_statistics()  → Compute all stats
  • DataSet.display_results()    → Show console output
  • DataSet.save_report()        → Generate report file

⚙️  ERROR HANDLING:
  ✓ FileNotFoundError handling
  ✓ Empty file detection
  ✓ Invalid value filtering
  ✓ User-friendly error messages
""")
    
    # Section 6: Data Format
    print_section("5. DATA FORMAT")
    print("""
NUMERICAL DATA (numerical_data.csv):
  85.5, 92.3, 78.1, 88.9, 76.2
  95.4, 82.7, 89.6, 73.5, 91.2
  87.8, 84.3, 79.9, 86.5, 80.1
  
  Supports:
  ✓ Comma-separated values (CSV)
  ✓ Line-separated values
  ✓ Mixed whitespace

CATEGORICAL DATA (categories.txt):
  Mathematics
  Physics
  Chemistry
  Biology
  Computer Science
  
  Format:
  ✓ One category per line
  ✓ Automatically deduplicated
  ✓ Extracted as unique values using sets
""")
    
    # Section 7: Usage Examples
    print_section("6. USAGE EXAMPLES")
    print("""
EXAMPLE 1: Run Main Application
  $ python dataset_analyzer.py

EXAMPLE 2: Run Advanced Examples
  $ python examples.py
  
EXAMPLE 3: Test the System
  $ python test_runner.py

EXAMPLE 4: Use in Your Code
  
  from dataset_analyzer import DataSet
  
  dataset = DataSet(performance_threshold=70.0)
  dataset.load_data('data/numerical_data.csv')
  dataset.load_categories('data/categories.txt')
  dataset.calculate_statistics()
  dataset.display_results()
  dataset.save_report('output/my_report.txt')

EXAMPLE 5: Use Pure Functions
  
  from dataset_analyzer import calculate_average, calculate_total
  
  data = [85.5, 92.3, 78.1, 88.9, 76.2]
  avg = calculate_average(data)
  total = calculate_total(data)
  print(f"Average: {avg:.2f}, Total: {total:.2f}")
""")
    
    # Section 8: Output
    print_section("7. EXPECTED OUTPUT")
    print("""
When you run the application, you'll see:

  ✓ Loading data messages
  ✓ Statistics calculation confirmation
  ✓ Formatted results table:
    - Total sum
    - Average value
    - Minimum value
    - Maximum value
    - Record count
  ✓ Performance evaluation (High Performance / Needs Improvement)
  ✓ Unique categories list
  ✓ Report file saved notification

The report file will be saved to: output/analysis_report.txt
""")
    
    # Section 9: Performance Threshold
    print_section("8. PERFORMANCE THRESHOLD")
    print("""
What is the Performance Threshold?

A configurable value (default: 65.0) used to evaluate performance:

  IF average >= threshold:
    Status = "High Performance"
  ELSE:
    Status = "Needs Improvement"

You can customize it:

  dataset = DataSet(performance_threshold=80.0)  # Higher threshold
  dataset = DataSet(performance_threshold=50.0)  # Lower threshold
""")
    
    # Section 10: Error Handling
    print_section("9. ERROR HANDLING")
    print("""
The system gracefully handles errors:

❌ FileNotFoundError
   → "Data file not found: [path]"
   → Application displays error but continues

❌ Empty File
   → "Data file is empty: [path]"
   → Caught and reported to user

❌ Invalid Values
   → "Skipping invalid numeric value: 'abc'"
   → Non-numeric values are filtered out

❌ No Data Loaded
   → "No data loaded. Please load data first."
   → Clear instruction for user action

All errors are caught and displayed with helpful messages.
""")
    
    # Section 11: Clean Code Principles
    print_section("10. CODE QUALITY & BEST PRACTICES")
    print("""
This system demonstrates:

✅ PEP 8 Compliance
   - Proper naming conventions
   - Consistent indentation
   - Clean syntax

✅ Object-Oriented Design
   - DataSet class encapsulation
   - Clear separation of concerns
   - Reusable components

✅ Functional Programming
   - Pure functions (no side effects)
   - Immutable data handling
   - Explicit loops for clarity

✅ Error Handling
   - Try-except blocks
   - Specific exception types
   - User-friendly messages

✅ Documentation
   - Comprehensive docstrings
   - Type hints
   - Inline comments
   - Clear variable names

✅ Code Organization
   - Pure functions section
   - Class definition section
   - Main entry point
   - Clean imports
""")
    
    # Section 12: Next Steps
    print_section("11. NEXT STEPS")
    print("""
1️⃣  RUN THE APPLICATION:
   python dataset_analyzer.py

2️⃣  EXPLORE EXAMPLES:
   python examples.py

3️⃣  READ DOCUMENTATION:
   Open and read README.md

4️⃣  EXAMINE THE CODE:
   Look at dataset_analyzer.py to understand the implementation

5️⃣  TRY YOUR OWN DATA:
   1. Create your own CSV file in data/ directory
   2. Update the file path in dataset_analyzer.py main()
   3. Run the application with your data

6️⃣  EXTEND THE SYSTEM:
   Add your own functions and classes
   Modify thresholds and calculations
   Create custom report formats
""")
    
    # Section 13: Troubleshooting
    print_section("12. TROUBLESHOOTING")
    print("""
Problem: "FileNotFoundError: Data file not found"
Solution: Ensure numerical_data.csv exists in data/ directory

Problem: "ValueError: No valid numeric values found"
Solution: Check data format - should be numbers separated by commas or newlines

Problem: "Cannot calculate average of an empty dataset"
Solution: Make sure to load data before calculating statistics

Problem: "ModuleNotFoundError" for csv/os/sys
Solution: These are standard library - they come with Python

Problem: Report file not generated
Solution: Check that output/ directory exists and is writable
""")
    
    # Section 14: Contact & Support
    print_section("13. FEATURES SUMMARY")
    print("""
✨ THIS SYSTEM INCLUDES:

Data Management:
  ✓ CSV and text file reading
  ✓ Flexible data format support
  ✓ Data validation and cleaning

Statistical Analysis:
  ✓ Sum, average, minimum, maximum
  ✓ Explicit loop-based calculations
  ✓ Performance threshold evaluation

Categorical Processing:
  ✓ Set-based uniqueness extraction
  ✓ Category counting
  ✓ Sorted category display

Error Handling:
  ✓ File validation
  ✓ Empty file detection
  ✓ Invalid value filtering
  ✓ User-friendly messages

Reporting:
  ✓ Console output formatting
  ✓ Structured report files
  ✓ Professional presentation
  ✓ Timestamp tracking

Code Quality:
  ✓ PEP 8 compliance
  ✓ Clean architecture
  ✓ Type hints
  ✓ Comprehensive documentation
""")
    
    # Final section
    print_section("YOU'RE READY!")
    print("""
Your Dataset Management and Analysis System is ready to use!

🚀 To get started:

   cd Dataset_Management_Analysis_System
   python dataset_analyzer.py

📖 For more information:
   - Read README.md for detailed documentation
   - Check examples.py for advanced usage patterns
   - Review dataset_analyzer.py source code

✨ Enjoy analyzing your datasets!
""")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGuide interrupted by user.")
        sys.exit(1)
