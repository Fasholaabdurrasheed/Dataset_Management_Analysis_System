"""
Dataset Management and Analysis System

A production-ready Python application for managing datasets and performing
basic statistical analysis. Follows clean architecture principles with modular
design, comprehensive error handling, and OOP structure.

Author: Dataset Analysis Team
Date: January 2026
"""

import csv
import os
import sys
from datetime import datetime
from typing import List, Tuple, Set, Dict


# ============================================================================
# PURE FUNCTIONS FOR STATISTICAL CALCULATIONS
# ============================================================================

def calculate_total(data: List[float]) -> float:
    """
    Calculate the total sum of all values in a dataset.
    
    Args:
        data: A list of numeric values
        
    Returns:
        The sum of all values in the dataset
        
    Raises:
        ValueError: If the dataset is empty
    """
    if not data:
        raise ValueError("Cannot calculate total of an empty dataset")
    
    total = 0.0
    for value in data:
        total += value
    
    return total


def calculate_average(data: List[float]) -> float:
    """
    Calculate the arithmetic mean of the dataset.
    
    Args:
        data: A list of numeric values
        
    Returns:
        The average (mean) of all values
        
    Raises:
        ValueError: If the dataset is empty
    """
    if not data:
        raise ValueError("Cannot calculate average of an empty dataset")
    
    total = calculate_total(data)
    count = 0
    for _ in data:
        count += 1
    
    return total / count


def calculate_minimum(data: List[float]) -> float:
    """
    Find the minimum value in the dataset.
    
    Args:
        data: A list of numeric values
        
    Returns:
        The smallest value in the dataset
        
    Raises:
        ValueError: If the dataset is empty
    """
    if not data:
        raise ValueError("Cannot find minimum of an empty dataset")
    
    min_value = data[0]
    for value in data:
        if value < min_value:
            min_value = value
    
    return min_value


def calculate_maximum(data: List[float]) -> float:
    """
    Find the maximum value in the dataset.
    
    Args:
        data: A list of numeric values
        
    Returns:
        The largest value in the dataset
        
    Raises:
        ValueError: If the dataset is empty
    """
    if not data:
        raise ValueError("Cannot find maximum of an empty dataset")
    
    max_value = data[0]
    for value in data:
        if value > max_value:
            max_value = value
    
    return max_value


def evaluate_performance(average: float, threshold: float) -> str:
    """
    Evaluate performance based on average against a threshold.
    
    Args:
        average: The calculated average value
        threshold: The performance threshold
        
    Returns:
        Performance status string ("High Performance" or "Needs Improvement")
    """
    if average >= threshold:
        return "High Performance"
    else:
        return "Needs Improvement"


# ============================================================================
# DATASET CLASS - CORE OBJECT-ORIENTED DESIGN
# ============================================================================

class DataSet:
    """
    A class for managing datasets and performing statistical analysis.
    
    Attributes:
        data (List[float]): The numerical dataset
        categories (Set[str]): Unique categorical values from separate file
        statistics (Dict): Computed statistics
        performance_threshold (float): Threshold for performance evaluation
    """
    
    def __init__(self, performance_threshold: float = 50.0):
        """
        Initialize the DataSet with default values.
        
        Args:
            performance_threshold: Threshold for performance evaluation (default: 50.0)
        """
        self.data: List[float] = []
        self.categories: Set[str] = set()
        self.statistics: Dict = {}
        self.performance_threshold = performance_threshold
    
    def load_data(self, file_path: str) -> bool:
        """
        Load numerical data from a CSV or text file.
        
        Supports both comma-separated and line-separated values.
        
        Args:
            file_path: Path to the data file
            
        Returns:
            True if data was loaded successfully, False otherwise
        """
        try:
            # Check if file exists
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"Data file not found: {file_path}")
            
            # Check if file is empty
            if os.path.getsize(file_path) == 0:
                raise ValueError(f"Data file is empty: {file_path}")
            
            self.data = []
            
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read().strip()
                
                if not content:
                    raise ValueError("Data file contains no data")
                
                # Try to parse as CSV first (comma-separated)
                try:
                    for line in content.split('\n'):
                        line = line.strip()
                        if line:
                            # Handle comma-separated values
                            values = line.split(',')
                            for value in values:
                                value = value.strip()
                                if value:
                                    try:
                                        numeric_value = float(value)
                                        self.data.append(numeric_value)
                                    except ValueError:
                                        print(f"⚠️  Warning: Skipping invalid numeric value: '{value}'")
                except Exception as e:
                    raise ValueError(f"Error parsing data file: {str(e)}")
            
            if not self.data:
                raise ValueError("No valid numeric values found in the data file")
            
            print(f"✓ Successfully loaded {len(self.data)} data points from {file_path}")
            return True
        
        except FileNotFoundError as e:
            print(f"❌ Error: {e}")
            return False
        except ValueError as e:
            print(f"❌ Error: {e}")
            return False
        except Exception as e:
            print(f"❌ Unexpected error loading data: {e}")
            return False
    
    def load_categories(self, file_path: str) -> bool:
        """
        Load categorical data from a file (one category per line).
        
        Args:
            file_path: Path to the categories file
            
        Returns:
            True if categories were loaded successfully, False otherwise
        """
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"Categories file not found: {file_path}")
            
            if os.path.getsize(file_path) == 0:
                raise ValueError(f"Categories file is empty: {file_path}")
            
            self.categories = set()
            
            with open(file_path, 'r', encoding='utf-8') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        self.categories.add(line)
            
            if not self.categories:
                raise ValueError("No categories found in the categories file")
            
            print(f"✓ Successfully loaded {len(self.categories)} unique categories from {file_path}")
            return True
        
        except FileNotFoundError as e:
            print(f"⚠️  Warning: {e}")
            return False
        except ValueError as e:
            print(f"⚠️  Warning: {e}")
            return False
        except Exception as e:
            print(f"⚠️  Warning: Unexpected error loading categories: {e}")
            return False
    
    def calculate_statistics(self) -> bool:
        """
        Calculate all statistical measures for the dataset.
        
        Returns:
            True if statistics were calculated successfully, False otherwise
        """
        try:
            if not self.data:
                raise ValueError("No data loaded. Please load data first.")
            
            # Calculate statistics using pure functions
            total = calculate_total(self.data)
            average = calculate_average(self.data)
            minimum = calculate_minimum(self.data)
            maximum = calculate_maximum(self.data)
            performance = evaluate_performance(average, self.performance_threshold)
            
            # Store statistics in dictionary
            self.statistics = {
                'total': total,
                'average': average,
                'minimum': minimum,
                'maximum': maximum,
                'count': len(self.data),
                'performance': performance,
                'unique_categories': len(self.categories),
                'threshold': self.performance_threshold
            }
            
            return True
        
        except ValueError as e:
            print(f"❌ Error: {e}")
            return False
        except Exception as e:
            print(f"❌ Unexpected error during calculation: {e}")
            return False
    
    def display_results(self) -> None:
        """
        Display formatted analysis results to the console.
        
        This method prints a comprehensive report of all calculated statistics.
        """
        if not self.statistics:
            print("❌ No statistics to display. Please calculate statistics first.")
            return
        
        print("\n" + "=" * 70)
        print("DATASET ANALYSIS REPORT".center(70))
        print("=" * 70)
        
        print(f"\n📊 STATISTICAL SUMMARY")
        print("-" * 70)
        print(f"  Total Number of Records        : {self.statistics['count']}")
        print(f"  Total Sum of Values            : {self.statistics['total']:,.2f}")
        print(f"  Average Value                  : {self.statistics['average']:,.2f}")
        print(f"  Minimum Value                  : {self.statistics['minimum']:,.2f}")
        print(f"  Maximum Value                  : {self.statistics['maximum']:,.2f}")
        
        print(f"\n📈 PERFORMANCE EVALUATION")
        print("-" * 70)
        print(f"  Performance Threshold          : {self.statistics['threshold']:,.2f}")
        print(f"  Performance Status             : {self.statistics['performance']}")
        
        if self.categories:
            print(f"\n🏷️  CATEGORICAL DATA")
            print("-" * 70)
            print(f"  Unique Categories              : {self.statistics['unique_categories']}")
            print(f"  Categories                     : {sorted(self.categories)}")
        
        print("\n" + "=" * 70 + "\n")
    
    def save_report(self, output_path: str) -> bool:
        """
        Save analysis results to a structured report file.
        
        Args:
            output_path: Path where the report should be saved
            
        Returns:
            True if report was saved successfully, False otherwise
        """
        try:
            if not self.statistics:
                raise ValueError("No statistics to save. Please calculate statistics first.")
            
            # Create output directory if it doesn't exist
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            with open(output_path, 'w', encoding='utf-8') as file:
                # Header
                file.write("=" * 70 + "\n")
                file.write("DATASET ANALYSIS REPORT\n")
                file.write("=" * 70 + "\n\n")
                
                # Timestamp
                file.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                # Statistical Summary
                file.write("STATISTICAL SUMMARY\n")
                file.write("-" * 70 + "\n")
                file.write(f"Total Number of Records        : {self.statistics['count']}\n")
                file.write(f"Total Sum of Values            : {self.statistics['total']:,.2f}\n")
                file.write(f"Average Value                  : {self.statistics['average']:,.2f}\n")
                file.write(f"Minimum Value                  : {self.statistics['minimum']:,.2f}\n")
                file.write(f"Maximum Value                  : {self.statistics['maximum']:,.2f}\n\n")
                
                # Performance Evaluation
                file.write("PERFORMANCE EVALUATION\n")
                file.write("-" * 70 + "\n")
                file.write(f"Performance Threshold          : {self.statistics['threshold']:,.2f}\n")
                file.write(f"Performance Status             : {self.statistics['performance']}\n\n")
                
                # Categorical Data
                if self.categories:
                    file.write("CATEGORICAL DATA\n")
                    file.write("-" * 70 + "\n")
                    file.write(f"Number of Unique Categories    : {self.statistics['unique_categories']}\n")
                    file.write("Categories List:\n")
                    for category in sorted(self.categories):
                        file.write(f"  - {category}\n")
                    file.write("\n")
                
                # Footer
                file.write("=" * 70 + "\n")
                file.write("End of Report\n")
                file.write("=" * 70 + "\n")
            
            print(f"✓ Report successfully saved to {output_path}")
            return True
        
        except ValueError as e:
            print(f"❌ Error: {e}")
            return False
        except IOError as e:
            print(f"❌ Error writing report: {e}")
            return False
        except Exception as e:
            print(f"❌ Unexpected error saving report: {e}")
            return False


# ============================================================================
# MAIN APPLICATION ENTRY POINT
# ============================================================================

def main() -> int:
    """
    Main entry point for the Dataset Analysis Application.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    try:
        print("\n" + "=" * 70)
        print("DATASET MANAGEMENT AND ANALYSIS SYSTEM".center(70))
        print("=" * 70 + "\n")
        
        # Define file paths
        data_file = os.path.join(os.path.dirname(__file__), 'data', 'numerical_data.csv')
        categories_file = os.path.join(os.path.dirname(__file__), 'data', 'categories.txt')
        output_file = os.path.join(os.path.dirname(__file__), 'output', 'analysis_report.txt')
        
        # Initialize dataset with performance threshold
        dataset = DataSet(performance_threshold=65.0)
        
        # Load data
        print("📂 LOADING DATA FILES")
        print("-" * 70)
        if not dataset.load_data(data_file):
            print("❌ Failed to load data. Exiting.")
            return 1
        
        # Load categories (non-critical)
        dataset.load_categories(categories_file)
        
        # Calculate statistics
        print("\n📊 CALCULATING STATISTICS")
        print("-" * 70)
        if not dataset.calculate_statistics():
            print("❌ Failed to calculate statistics. Exiting.")
            return 1
        print("✓ Statistics calculated successfully")
        
        # Display results
        dataset.display_results()
        
        # Save report
        print("💾 SAVING REPORT")
        print("-" * 70)
        if not dataset.save_report(output_file):
            print("⚠️  Warning: Could not save report, but analysis is complete.")
        
        print("✓ Analysis complete!")
        print("\n" + "=" * 70 + "\n")
        return 0
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user.")
        return 1
    except Exception as e:
        print(f"\n❌ Critical error: {e}")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
