import sys
import os

# Force the current directory into Python's search path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from services.sensei import Sensei
    print("✅ Import successful!")
except ImportError as e:
    print(f"❌ Still failing to import: {e}")
    sys.exit(1)

def run_test():
    sensei = Sensei()
    
    # Sample Data
    problem = "Find the maximum sum of a contiguous subarray of size K."
    code = "def max_sum(arr, k): pass # Sliding Window Placeholder"
    reflection = "I used a sliding window because the constraints were linear."

    print("⚡ Calling the Sensei...")
    result = sensei.grade_reflection(problem, code, reflection)
    
    print("\n--- SENSEI'S VERDICT ---")
    print(result)

if __name__ == "__main__":
    run_test()