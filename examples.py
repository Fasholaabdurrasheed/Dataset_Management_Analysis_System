"""
USAGE EXAMPLES - Dataset Management and Analysis System

This file demonstrates various ways to use the Dataset Analysis System
for different scenarios and use cases.
"""

from dataset_analyzer import DataSet, calculate_total, calculate_average
import os


# ============================================================================
# EXAMPLE 1: BASIC USAGE - Default Configuration
# ============================================================================

def example_1_basic_usage():
    """
    Basic usage with default configuration.
    Loads data, calculates stats, and displays results.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 1: BASIC USAGE".center(70))
    print("=" * 70)
    
    # Create dataset with default threshold (50.0)
    dataset = DataSet()
    
    # Load data from file
    data_file = os.path.join(os.path.dirname(__file__), 'data', 'numerical_data.csv')
    if dataset.load_data(data_file):
        # Calculate statistics
        if dataset.calculate_statistics():
            # Display results
            dataset.display_results()


# ============================================================================
# EXAMPLE 2: CUSTOM PERFORMANCE THRESHOLD
# ============================================================================

def example_2_custom_threshold():
    """
    Using a custom performance threshold for evaluation.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 2: CUSTOM PERFORMANCE THRESHOLD".center(70))
    print("=" * 70)
    
    # Create dataset with custom threshold
    dataset = DataSet(performance_threshold=80.0)
    
    data_file = os.path.join(os.path.dirname(__file__), 'data', 'numerical_data.csv')
    if dataset.load_data(data_file):
        if dataset.calculate_statistics():
            print(f"\n📊 Dataset Performance Evaluation (Threshold: {dataset.performance_threshold})")
            print(f"Average: {dataset.statistics['average']:.2f}")
            print(f"Status: {dataset.statistics['performance']}")


# ============================================================================
# EXAMPLE 3: DIRECT FUNCTION USAGE
# ============================================================================

def example_3_pure_functions():
    """
    Using pure functions directly for calculations.
    These functions don't modify the original data.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 3: PURE FUNCTIONS (FUNCTIONAL PROGRAMMING)".center(70))
    print("=" * 70)
    
    # Sample data
    scores = [85.5, 92.3, 78.1, 88.9, 76.2, 95.4, 82.7, 89.6]
    
    print(f"\nSample Data: {scores}")
    print("-" * 70)
    
    # Call pure functions
    total = calculate_total(scores)
    average = calculate_average(scores)
    
    print(f"Total Sum     : {total:.2f}")
    print(f"Average       : {average:.2f}")
    print(f"Data unchanged: {scores}")  # Original data not modified


# ============================================================================
# EXAMPLE 4: ERROR HANDLING
# ============================================================================

def example_4_error_handling():
    """
    Demonstrates error handling for various failure scenarios.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 4: ERROR HANDLING".center(70))
    print("=" * 70)
    
    dataset = DataSet()
    
    # Attempt to load non-existent file
    print("\n1. Attempting to load non-existent file:")
    dataset.load_data('non_existent_file.csv')
    
    # Attempt to calculate stats without loading data
    print("\n2. Attempting to calculate stats without data:")
    dataset.calculate_statistics()
    
    # Valid data load
    print("\n3. Loading valid data:")
    data_file = os.path.join(os.path.dirname(__file__), 'data', 'numerical_data.csv')
    dataset.load_data(data_file)
    
    # Now stats calculation works
    print("\n4. Statistics calculation (now successful):")
    dataset.calculate_statistics()
    print(f"   Average: {dataset.statistics['average']:.2f}")


# ============================================================================
# EXAMPLE 5: CATEGORICAL DATA PROCESSING
# ============================================================================

def example_5_categories():
    """
    Processing and analyzing categorical data using sets.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 5: CATEGORICAL DATA PROCESSING".center(70))
    print("=" * 70)
    
    dataset = DataSet()
    
    # Load numerical data
    data_file = os.path.join(os.path.dirname(__file__), 'data', 'numerical_data.csv')
    dataset.load_data(data_file)
    
    # Load categorical data
    categories_file = os.path.join(os.path.dirname(__file__), 'data', 'categories.txt')
    dataset.load_categories(categories_file)
    
    # Calculate stats (includes category count)
    dataset.calculate_statistics()
    
    # Display categories
    print(f"\n📊 Category Analysis")
    print("-" * 70)
    print(f"Total Unique Categories: {dataset.statistics['unique_categories']}")
    print(f"\nCategories (Sorted):")
    for i, category in enumerate(sorted(dataset.categories), 1):
        print(f"  {i}. {category}")


# ============================================================================
# EXAMPLE 6: GENERATING REPORTS
# ============================================================================

def example_6_report_generation():
    """
    Generating analysis reports in various formats.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 6: REPORT GENERATION".center(70))
    print("=" * 70)
    
    dataset = DataSet(performance_threshold=75.0)
    
    data_file = os.path.join(os.path.dirname(__file__), 'data', 'numerical_data.csv')
    categories_file = os.path.join(os.path.dirname(__file__), 'data', 'categories.txt')
    
    # Load and calculate
    dataset.load_data(data_file)
    dataset.load_categories(categories_file)
    dataset.calculate_statistics()
    
    # Generate multiple reports
    output_dir = os.path.join(os.path.dirname(__file__), 'output')
    
    report1 = os.path.join(output_dir, 'report_example6_v1.txt')
    dataset.save_report(report1)
    
    # Display report content
    print("\n📄 Generated Report Preview:")
    print("-" * 70)
    with open(report1, 'r') as f:
        print(f.read())


# ============================================================================
# EXAMPLE 7: WORKING WITH CUSTOM DATA
# ============================================================================

def example_7_custom_data():
    """
    Creating and analyzing custom datasets programmatically.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 7: CUSTOM DATA ANALYSIS".center(70))
    print("=" * 70)
    
    # Create dataset
    dataset = DataSet(performance_threshold=70.0)
    
    # Load custom data directly (without file)
    dataset.data = [92.5, 87.3, 79.8, 95.1, 88.2, 91.6, 84.5, 89.7, 86.3, 93.2]
    dataset.categories = {'Advanced Python', 'Data Science', 'Web Development', 'DevOps'}
    
    print(f"\n📊 Custom Dataset Analysis")
    print("-" * 70)
    print(f"Data Points: {dataset.data}")
    print(f"Categories: {sorted(dataset.categories)}")
    
    # Calculate statistics
    dataset.calculate_statistics()
    
    print(f"\nStatistics:")
    print(f"  Total: {dataset.statistics['total']:.2f}")
    print(f"  Average: {dataset.statistics['average']:.2f}")
    print(f"  Min: {dataset.statistics['minimum']:.2f}")
    print(f"  Max: {dataset.statistics['maximum']:.2f}")
    print(f"  Performance: {dataset.statistics['performance']}")


# ============================================================================
# EXAMPLE 8: BATCH PROCESSING MULTIPLE FILES
# ============================================================================

def example_8_batch_processing():
    """
    Processing multiple datasets in sequence.
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 8: BATCH PROCESSING".center(70))
    print("=" * 70)
    
    # Simulate multiple datasets
    datasets_to_analyze = [
        {'name': 'Dataset 1', 'threshold': 60.0, 'data': [75, 85, 92, 68, 88, 79]},
        {'name': 'Dataset 2', 'threshold': 70.0, 'data': [95, 87, 92, 91, 89, 93]},
        {'name': 'Dataset 3', 'threshold': 80.0, 'data': [65, 72, 78, 75, 68, 70]},
    ]
    
    results = []
    
    for ds_info in datasets_to_analyze:
        dataset = DataSet(performance_threshold=ds_info['threshold'])
        dataset.data = ds_info['data']
        dataset.calculate_statistics()
        
        results.append({
            'name': ds_info['name'],
            'average': dataset.statistics['average'],
            'performance': dataset.statistics['performance']
        })
    
    # Display results summary
    print(f"\n📊 Batch Processing Results")
    print("-" * 70)
    print(f"{'Dataset':<15} {'Average':<12} {'Performance':<20}")
    print("-" * 70)
    
    for result in results:
        print(f"{result['name']:<15} {result['average']:<12.2f} {result['performance']:<20}")


# ============================================================================
# MAIN - RUN ALL EXAMPLES
# ============================================================================

def main():
    """Run all usage examples."""
    
    print("\n" + "=" * 70)
    print("DATASET MANAGEMENT AND ANALYSIS SYSTEM - USAGE EXAMPLES".center(70))
    print("=" * 70)
    
    try:
        example_1_basic_usage()
        example_2_custom_threshold()
        example_3_pure_functions()
        example_4_error_handling()
        example_5_categories()
        example_6_report_generation()
        example_7_custom_data()
        example_8_batch_processing()
        
        print("\n" + "=" * 70)
        print("ALL EXAMPLES COMPLETED SUCCESSFULLY".center(70))
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}\n")


if __name__ == "__main__":
    main()
