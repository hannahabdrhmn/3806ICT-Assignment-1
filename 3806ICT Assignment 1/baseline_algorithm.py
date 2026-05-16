"""
Farah Hannah Abdurahman, 5353326
3806ICT Logic and Automated Reasoning
Assignment 1: Improving A Baseline Naive Backwards Proof Search Algorithm: Algorithm 2

This section is the baseline algorithm for naive backward proof search solver.
It works by analysing parsed formulas; detects its respective logical operators (AND, OR, IMPLIES), trying to prove
formulas recursively by use of assumptions, applying proof rules, and returning if a formula can/can't be proven using
TRUE / FALSE.
"""

# Step 1: Create analyse_parsed_formula function to detect logical operator used in the formula.
def analyse_parsed_formula(parsed_formula):

    # Create a condition for when parsed_formula is a tuple (e.g. "and", "A", "B"), and not atomic (e.g. "A").
    if isinstance(parsed_formula, tuple):

        # This checks the first value in the tuple (the logical operator).
        logical_operator = parsed_formula[0]

        # Step 2: Create three different conditions for parsed formula:
        # If formula uses AND:
        if logical_operator == "and":
            return "Logical operator = AND"

        # If formula uses OR:
        if logical_operator == "or":
            return "Logical operator = OR"

        # If formula uses IMPLIES:
        if logical_operator == "implies":
            return "Logical operator = IMPLIES"

    # Return logical_operator as above when it is a tuple, or below when it is an atomic formula.
    return "Logical Operator = None detected; it is an atomic formula."

# Step 3: Create a baseline proof checker function to check if the parsed formula can be proven.
def baseline_proof_checker(parsed_formula, assumptions = None):

    # Create an empty list to store assumptions with condition that assumptions do not exist yet.
    if assumptions is None:
        assumptions = []

    # Step 4: Create different conditions to tackle different logical operators:

    # If formula uses AND:
    # Create an empty list to address assumptions with conditions it is from AND formula.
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

    # If formula is atomic:
    if not isinstance(parsed_formula, tuple):

        # Return parsed_formula back into assumptions, as it cannot be broken down further.
        return parsed_formula in assumptions

    # This checks the first value in the tuple (the logical operator).
    logical_operator = parsed_formula[0]

    # If formula uses IMPLIES:
    if logical_operator == "implies":

        # Separate formula into left and right side.
        left_side = parsed_formula[1]
        right_side = parsed_formula[2]

        # Add left side into assumptions list.
        new_assumptions = assumptions + [left_side]

        # Return the checked formula to now prove RHS using the new assumption.
        return baseline_proof_checker(right_side, new_assumptions)

    # If formula uses OR:
    if logical_operator == "or":
        left_side = parsed_formula[1]
        right_side = parsed_formula[2]

        # Return the checked formula to prove either LHS or RHS (using usual assumptions list).
        return(
            baseline_proof_checker(left_side, assumptions)
            or baseline_proof_checker(right_side, assumptions)
        )

    # Otherwise, if no proof rule applies, return False.
    return False
