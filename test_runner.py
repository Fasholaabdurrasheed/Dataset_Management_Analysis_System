#!/usr/bin/env python3
"""
Test script to verify the Dataset Management and Analysis System.
Runs the main application and validates output.
"""

import subprocess
import sys
import os

def run_tests():
    """Execute the application and verify results."""
    
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    app_file = os.path.join(script_dir, 'dataset_analyzer.py')
    
    print("Running Dataset Analysis System...\n")
    
    # Run the main application
    try:
        result = subprocess.run(
            [sys.executable, app_file],
            capture_output=False,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("\n✓ Application executed successfully!")
            
            # Verify output file exists
            output_file = os.path.join(script_dir, 'output', 'analysis_report.txt')
            if os.path.exists(output_file):
                print(f"✓ Output report generated at: {output_file}")
                print("\n" + "=" * 70)
                print("GENERATED REPORT CONTENT:")
                print("=" * 70)
                with open(output_file, 'r') as f:
                    print(f.read())
            else:
                print("⚠️  Output report not found")
            
            return 0
        else:
            print(f"\n❌ Application failed with exit code {result.returncode}")
            return 1
    
    except subprocess.TimeoutExpired:
        print("❌ Application timed out")
        return 1
    except Exception as e:
        print(f"❌ Error running application: {e}")
        return 1


if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
