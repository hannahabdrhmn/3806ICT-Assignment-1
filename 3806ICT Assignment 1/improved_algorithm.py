"""
Farah Hannah Abdurahman, 5353326
3806ICT Logic and Automated Reasoning
Assignment 1: Improving A Baseline Naive Backwards Proof Search Algorithm: Algorithm 2

This section is the improved baseline Algorithm 2 for naive backward proof search solver.

There were 3 problems identified in the previous baseline algorithm:
1. Duplicate assumptions increase proof time and cause repetitive recursive searches;
2. Repeatedly solving identical proof states due to lack of memory storage; and
3. Increased proof-search cost caused by revisiting failed recursive paths.

The implemented improvements are:
1. Implementation of memory using dictionaries for memoization (storage of previously solved proof formulas);
2. Identification & removal of duplicated assumptions; and
3. Implementation of recursive AND proof handling.

These improvements aim to reduce repetitive recursive proof searches, improve proof-state handling, and increase the
number of formulas that can be solved automatically.
"""

# Step 1: Create remove_duplicate_assumptions function to tackle Problem 1.
def remove_duplicate_assumptions(assumptions):

    # Create an empty list to store all unique assumptions (no duplicates/existence of assumption inside list yet).
    unique_assumptions = []

    # Loop to check through each assumption.
    for assumption in assumptions:

        # If assumption is not in list yet, add it into unique_assumptions.
        if assumption not in unique_assumptions:
            unique_assumptions.append(assumption)

    return unique_assumptions

# Step 2: Create an improved_proof_checker function to implement improvements.
def improved_proof_checker(parsed_formula, assumptions = None, solved_formulas = None):

    # Create an empty list to store assumptions with condition that assumptions do not exist yet.
    if assumptions is None:
        assumptions = []

    # Step 3: Create a dictionary to store all previously solved proof formulas with its proof result (key-value pairs),
    # to tackle Problem 2 & 3.
    if solved_formulas is None:
        solved_formulas = {}

    # Remove duplicated assumptions BEFORE continuing proof search.
    assumptions = remove_duplicate_assumptions(assumptions)

    # Create a separated_assumptions list specifically for AND formulas:
    separated_assumptions = []

    # Create a loop to go through each assumption in assumptions list.
    for assumption in assumptions:

        # This condition checks if the assumption is from AND formula.
        if isinstance(assumption, tuple) and assumption[0] == "and":

            # If so, add both LHS and RHS separately into assumptions.
            separated_assumptions.append(assumption[1])
            separated_assumptions.append(assumption[2])

        # If assumption is not from AND, keep it unchanged as is.
        else:
            separated_assumptions.append(assumption)

    # This reassigns old assumptions with updated assumptions (without logical operators).
    assumptions = separated_assumptions

    # This removes duplicate assumptions.
    assumptions = remove_duplicate_assumptions(assumptions)

    # Create unique proof state for storage.
    # Convert parsed formula and assumptions into unchangeable dictionary keys for memoization.
    proof_state = (str(parsed_formula), tuple(map(str, assumptions)))

    # If proof state already solved previously, return the stored result:
    if proof_state in solved_formulas:
        return solved_formulas[proof_state]

    # If formula is atomic:
    if not isinstance(parsed_formula, tuple):

        # Checks if atomic formula already exists in assumptions.
        result = parsed_formula in assumptions

        # Store the proof formula and it's result into the dictionary.
        solved_formulas[proof_state] = result
        return result

    # This checks the first value in the tuple (the logical operator).
    logical_operator = parsed_formula[0]

    # If formula uses IMPLIES:
    if logical_operator == "implies":

        # Separate formula into left and right side.
        left_side = parsed_formula[1]
        right_side = parsed_formula[2]

        # Add left side into assumptions list.
        new_assumptions = assumptions + [left_side]

        # Remove duplicated assumptions BEFORE continuing proof search.
        new_assumptions = remove_duplicate_assumptions(new_assumptions)

        # Recursively checks the formula to prove RHS.
        result = improved_proof_checker(right_side, new_assumptions, solved_formulas)

        # Store the proof formula and it's result into the dictionary.
        solved_formulas[proof_state] = result
        return result

    # If formula uses AND:
    if logical_operator == "and":
        left_side = parsed_formula[1]
        right_side = parsed_formula[2]

        # Recursively checks the formula to prove both LHS and RHS.
        result = (improved_proof_checker(left_side, assumptions, solved_formulas)
                  and improved_proof_checker(right_side, assumptions, solved_formulas)
                  )

        # Store the proof formula and it's result into the dictionary.
        solved_formulas[proof_state] = result
        return result

    # If formula uses OR:
    if logical_operator == "or":
        left_side = parsed_formula[1]
        right_side = parsed_formula[2]

        # Return the checked formula to prove either LHS or RHS.
        result = (improved_proof_checker(left_side, assumptions, solved_formulas)
                or improved_proof_checker(right_side, assumptions, solved_formulas)
        )

        # Store the proof formula and it's result into the dictionary.
        solved_formulas[proof_state] = result
        return result

    # Otherwisestore the proof formula and return False.
    solved_formulas[proof_state] = False
    return False