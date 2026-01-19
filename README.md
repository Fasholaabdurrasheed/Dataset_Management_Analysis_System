# Dataset Management and Analysis System

A production-ready Python application for managing datasets and performing statistical analysis. Built with clean architecture, modular design, and comprehensive error handling.

## Overview

This system provides a robust, enterprise-grade solution for:
- **Loading and validating** numerical datasets from CSV/text files
- **Computing statistical measures** (total, average, minimum, maximum)
- **Processing categorical data** using sets for uniqueness
- **Evaluating performance** against configurable thresholds
- **Generating formatted reports** for analysis results
- **Comprehensive error handling** with user-friendly messages

## Features

### ✨ Core Functionality

1. **File Handling**
   - Read CSV and text files with numerical data
   - Support for both comma-separated and line-separated values
   - Robust file validation and error detection

2. **Statistical Analysis**
   - Calculate total sum of values
   - Compute average (arithmetic mean)
   - Find minimum and maximum values
   - Count data points
   - All calculations use explicit loops (no built-in aggregation)

3. **Categorical Processing**
   - Load categorical data from separate files
   - Extract unique categories using Python sets
   - Display count and list of unique categories

4. **Performance Evaluation**
   - Configurable performance threshold (default: 65.0)
   - Conditional evaluation: "High Performance" or "Needs Improvement"
   - Based on comparison of calculated average with threshold

5. **Reporting**
   - Console output with formatted statistics
   - Structured text report file generation
   - Timestamp and comprehensive analysis summary

6. **Error Handling**
   - FileNotFoundError handling
   - Empty file detection
   - Invalid/non-numeric value handling
   - User-friendly error messages
   - Graceful exception management

## Project Structure

```
Dataset_Management_Analysis_System/
├── dataset_analyzer.py          # Main application with DataSet class
├── test_runner.py               # Test and verification script
├── README.md                     # This file
├── data/
│   ├── numerical_data.csv       # Sample numerical dataset
│   └── categories.txt           # Sample categorical data
└── output/
    └── analysis_report.txt      # Generated analysis report
```

## Installation and Setup

### Prerequisites
- Python 3.7 or higher
- Standard Python libraries (no external dependencies)

### Quick Start

1. **Navigate to the project directory**
   ```bash
   cd Dataset_Management_Analysis_System
   ```

2. **Run the application**
   ```bash
   python dataset_analyzer.py
   ```

3. **Run tests** (optional)
   ```bash
   python test_runner.py
   ```

## Usage

### Running the Application

The application runs automatically with sample data files:

```bash
python dataset_analyzer.py
```

**Expected Output:**
- Console display of statistical summary
- Performance evaluation result
- Categorical data summary (if available)
- Report saved to `output/analysis_report.txt`

### Using the DataSet Class Programmatically

```python
from dataset_analyzer import DataSet

# Create dataset instance
dataset = DataSet(performance_threshold=65.0)

# Load numerical data
dataset.load_data('data/numerical_data.csv')

# Load categorical data (optional)
dataset.load_categories('data/categories.txt')

# Calculate statistics
dataset.calculate_statistics()

# Display results
dataset.display_results()

# Save report
dataset.save_report('output/my_report.txt')
```

### Using Pure Functions Directly

```python
from dataset_analyzer import (
    calculate_total,
    calculate_average,
    calculate_minimum,
    calculate_maximum
)

data = [85.5, 92.3, 78.1, 88.9, 76.2]

total = calculate_total(data)           # 421.0
average = calculate_average(data)       # 84.2
minimum = calculate_minimum(data)       # 76.2
maximum = calculate_maximum(data)       # 92.3
```

## Code Architecture

### Pure Functions (Functional Programming)
Located at the top of `dataset_analyzer.py`, these functions:
- Accept a list of numeric values
- Return computed results
- Do not modify original data (immutability principle)
- Use explicit loops for calculations

Functions implemented:
- `calculate_total(data)` - Sum using for loop
- `calculate_average(data)` - Mean using explicit loop division
- `calculate_minimum(data)` - Min value via comparison loop
- `calculate_maximum(data)` - Max value via comparison loop
- `evaluate_performance(average, threshold)` - Conditional evaluation

### DataSet Class (Object-Oriented Design)
Core class managing the analysis workflow:

**Attributes:**
- `data: List[float]` - Numerical dataset
- `categories: Set[str]` - Unique categorical values
- `statistics: Dict` - Computed results
- `performance_threshold: float` - Performance evaluation threshold

**Methods:**
- `load_data(file_path)` - Load and validate numerical data
- `load_categories(file_path)` - Load categorical data
- `calculate_statistics()` - Compute all statistical measures
- `display_results()` - Print formatted console output
- `save_report(output_path)` - Generate report file

### Error Handling Strategy
- **Try-except blocks** around file operations
- **Input validation** for data integrity
- **Type hints** for code clarity
- **User-friendly messages** with visual indicators (✓, ❌, ⚠️)
- **Graceful degradation** (e.g., categories are optional)

## Sample Data Format

### numerical_data.csv
```
85.5, 92.3, 78.1, 88.9, 76.2
95.4, 82.7, 89.6, 73.5, 91.2
87.8, 84.3, 79.9, 86.5, 80.1
```

Supports:
- Comma-separated values
- Line-separated values
- Mixed whitespace

### categories.txt
```
Mathematics
Physics
Chemistry
Biology
Computer Science
```

One category per line, automatically deduplicated using sets.

## Sample Output

```
======================================================================
DATASET MANAGEMENT AND ANALYSIS SYSTEM
======================================================================

📂 LOADING DATA FILES
----------------------------------------------------------------------
✓ Successfully loaded 25 data points from data/numerical_data.csv
✓ Successfully loaded 8 unique categories from data/categories.txt

📊 CALCULATING STATISTICS
----------------------------------------------------------------------
✓ Statistics calculated successfully

======================================================================
DATASET ANALYSIS REPORT
======================================================================

📊 STATISTICAL SUMMARY
----------------------------------------------------------------------
  Total Number of Records        : 25
  Total Sum of Values            : 2,109.20
  Average Value                  : 84.37
  Minimum Value                  : 72.40
  Maximum Value                  : 95.40

📈 PERFORMANCE EVALUATION
----------------------------------------------------------------------
  Performance Threshold          : 65.00
  Performance Status             : High Performance

🏷️  CATEGORICAL DATA
----------------------------------------------------------------------
  Unique Categories              : 8
  Categories                     : ['Biology', 'Chemistry', 'Computer Science', ...]

======================================================================

💾 SAVING REPORT
----------------------------------------------------------------------
✓ Report successfully saved to output/analysis_report.txt
✓ Analysis complete!

======================================================================
```

## Python Best Practices Implemented

✅ **PEP 8 Compliance**
- Proper naming conventions (snake_case, CamelCase)
- Consistent indentation (4 spaces)
- Line length within limits
- Proper spacing around operators

✅ **Code Documentation**
- Module-level docstrings
- Function docstrings with Args, Returns, Raises
- Inline comments for complex logic
- Clear variable naming

✅ **Object-Oriented Design**
- Single Responsibility Principle
- Clean separation of concerns
- Reusable and extensible architecture
- Proper encapsulation

✅ **Error Handling**
- Specific exception catching
- Defensive programming
- Meaningful error messages
- Graceful degradation

✅ **Type Hints**
- Function parameter types
- Return type annotations
- Improved code readability
- Better IDE support

✅ **Clean Code**
- Pure functions with no side effects
- Immutability where applicable
- Explicit loops (no obscure comprehensions)
- Readable and maintainable code

## Extending the System

### Adding Custom Analysis Functions

```python
def calculate_median(data: List[float]) -> float:
    """Calculate the median value."""
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n % 2 == 1:
        return sorted_data[n // 2]
    else:
        return (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2
```

### Adding New Data Sources

```python
dataset = DataSet()
dataset.load_data('new_data/file1.csv')
# or parse from different sources
dataset.data.extend([1, 2, 3, 4, 5])
```

### Custom Report Formats

Modify the `save_report()` method to generate JSON, CSV, or HTML reports.

## Performance Characteristics

- **Time Complexity**: O(n) for all statistical calculations (single pass)
- **Space Complexity**: O(n) for storing the dataset
- **File I/O**: Optimized with single-pass reading
- **Memory**: Efficient handling of large datasets

## Testing

Run the test script to validate the system:

```bash
python test_runner.py
```

This will:
1. Execute the main application
2. Verify output file generation
3. Display the generated report
4. Validate successful execution

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `FileNotFoundError` | Ensure CSV and categories files exist in `data/` directory |
| Invalid numeric values | Non-numeric values are skipped with warnings |
| Empty file | Application will display error and request valid data |
| Permission denied | Check file permissions on output directory |
| No categories file | Categories are optional; application continues without them |

## License

This project is provided as-is for educational and commercial use.

## Version History

- **v1.0** (January 2026) - Initial release with core functionality

---

**Built with Python 3.x | Clean Architecture | Production-Ready**
