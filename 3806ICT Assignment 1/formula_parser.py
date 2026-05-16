"""
Farah Hannah Abdurahman, 5353326
3806ICT Logic and Automated Reasoning
Assignment 1: Improving A Baseline Naive Backwards Proof Search Algorithm: Algorithm 2

This is the parser section, designed to read logic formulas:
1. AND = &
2. OR = |
3. IMPLIES = ->
"""

# Step 1: Create formula_parser function to read, parse, and analyse logic formulas.
# .strip() used to remove spaces.
def formula_parser(formula):
    formula = formula.strip()

    # Step 2: Create three different conditions for formulas:

    # If formula uses IMPLIES (->):
    if "->" in formula:

        # Split the formula into 2 sides, 1 = once only.
        left_side, right_side = formula.split("->", 1)

        # This runs recursive parsing on both sides, returning back the complete parsed formula,
        # where both sides use .strip() to remove spaces.
        return("implies",
               formula_parser(left_side.strip()),
               formula_parser(right_side.strip())
               )

    # If formula uses AND (&):
    if "&" in formula:
        left_side, right_side = formula.split("&", 1)
        return("and",
               formula_parser(left_side.strip()),
               formula_parser(right_side.strip())
               )
    # If formula uses OR (|):
    if "|" in formula:
        left_side, right_side = formula.split("|", 1)
        return("or",
               formula_parser(left_side.strip()),
               formula_parser(right_side.strip())
               )

    # Step 3: Return back completed parsed formula.
    return formula
