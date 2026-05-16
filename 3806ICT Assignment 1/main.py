"""
Farah Hannah Abdurahman, 5353326
3806ICT Logic and Automated Reasoning
Assignment 1: Improving A Baseline Naive Backwards Proof Search Algorithm: Algorithm 2

This is the main section, which is to:
Read formulas from datasets, test formula_parser, detect operators, run proof checker, and print all results.
"""

# Step 1: Import all necessary module and functions from different files into main program:
import time
from formula_parser import formula_parser
from baseline_algorithm import analyse_parsed_formula, baseline_proof_checker
from improved_algorithm import improved_proof_checker

# Step 2: Create a main function to open, go through, and print parsed formulas from datasets.
def main():

    # Specify which dataset file to use. ***CHANGE HERE***
    dataset_file = "datasets/hard_dataset.txt"

    # Open the dataset file.
    with open(dataset_file, 'rt') as f:

        # Create a list to store formulas, where each formula has been read and removed of spaces.
        formulas = [line.strip() for line in f if line.strip()]

        # This informs how many formulas are in the dataset, and ensure correct dataset is run.
        print(f"\nSuccessfully loaded {len(formulas)} formulas from {dataset_file}:")

    # This counts no. of formula parsed in dataset.
    formula_counter = 1

    # Create lists to store total time taken for each formula.
    baseline_total_times = []
    improved_total_times = []

    # Step 3: Create a for loop to parse each formula in dataset.
    for formula in formulas:

        # Parse the formula and detect its logical operator(s).
        parsed_formula = formula_parser(formula)
        logical_operator = analyse_parsed_formula(parsed_formula)

        # Run the baseline proof checker & calculate the total time taken to solve the proof problem.
        baseline_starting_time = time.perf_counter()
        baseline_proof_result = baseline_proof_checker(parsed_formula)
        baseline_ending_time = time.perf_counter()
        baseline_total_time = baseline_ending_time - baseline_starting_time
        baseline_total_times.append(baseline_total_time)

        # Run the improved proof checker & calculate the total time taken to solve the proof problem.
        improved_starting_time = time.perf_counter()
        improved_proof_result = improved_proof_checker(parsed_formula)
        improved_ending_time = time.perf_counter()
        improved_total_time = improved_ending_time - improved_starting_time
        improved_total_times.append(improved_total_time)

        # This prints the current no. of formula being parsed.
        print(f"\nFormula No. {formula_counter}")

        # Print the original formula before parsing.
        print("\nOriginal formula:", formula)

        # Print formula after parsing.
        print("Parsed formula:", parsed_formula)

        # Print the logical operator used in the formula.
        print(logical_operator)

        # This accumulates into the counter.
        formula_counter += 1

        # Display assumptions when formula uses IMPLIES:
        if isinstance(parsed_formula, tuple) and parsed_formula[0] == "implies":
            initial_assumption = parsed_formula[1]
            print("Generated assumptions:", initial_assumption)

        # Print baseline proof checker results & total time taken.
        print("\nBaseline proof checker result:", baseline_proof_result)
        print(f"Total time taken: {baseline_total_time:.10f}s")

        # Print improved proof checker results & total time taken.
        print("Improved proof checker result:", improved_proof_result)
        print(f"Total time taken: {improved_total_time:.10f}s")

    # Step 4: Calculate and print average time taken for both algorithms.
    average_baseline_time = (sum(baseline_total_times) / len(baseline_total_times))
    average_improved_time = (sum(improved_total_times) / len(improved_total_times))

    print(f"\nAverage baseline time taken: {average_baseline_time:.10f}s")
    print(f"Average improved time taken: {average_improved_time:.10f}s")

# Step 5: Run main program.
if __name__ == "__main__":
    main()
