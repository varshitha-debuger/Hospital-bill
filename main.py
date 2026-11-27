"""
Hospital Billing and Patient Classification
Academic demonstration using sample billing and concession rules.
All rates and policies are illustrative, not a real hospital's tariff.
"""

# Sample conditional concession policy
SENIOR_AGE = 60
SENIOR_CONCESSION_PERCENT = 10.0
LOW_INCOME_LIMIT = 15000.0
LOW_INCOME_CONCESSION_PERCENT = 15.0
MAX_CONCESSION_PERCENT = 20.0

# Sample payment classification policy
FULL_PAYMENT_RATIO = 1.0
PARTIAL_PAYMENT_MINIMUM = 0.0


def get_non_negative_amount(prompt):
    """Read a non-negative monetary amount."""
    while True:
        try:
            amount = float(input(prompt))
            if amount >= 0:
                return amount
            print("Amount cannot be negative. Try again.")
        except ValueError:
            print("Invalid input. Enter a numeric amount.")


def get_positive_integer(prompt):
    """Read a positive whole number."""
    while True:
        try:
            number = int(input(prompt))
            if number > 0:
                return number
            print("Enter a whole number greater than zero.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def calculate_subtotal(consultation, diagnostic, treatment):
    """Add the three categories of hospital charges."""
    return consultation + diagnostic + treatment


def determine_concession(age, monthly_income):
    """
    Apply the highest eligible sample concession.
    Senior concession: age 60 or above.
    Low-income concession: monthly income at or below Rs. 15,000.
    The concessions do not stack; maximum concession is capped at 20%.
    """
    concession_percent = 0.0
    reason = "No concession"

    if age >= SENIOR_AGE:
        concession_percent = SENIOR_CONCESSION_PERCENT
        reason = "Senior citizen concession"

    if monthly_income <= LOW_INCOME_LIMIT:
        if LOW_INCOME_CONCESSION_PERCENT > concession_percent:
            concession_percent = LOW_INCOME_CONCESSION_PERCENT
            reason = "Low-income concession"

    if concession_percent > MAX_CONCESSION_PERCENT:
        concession_percent = MAX_CONCESSION_PERCENT

    return concession_percent, reason


def calculate_bill(consultation, diagnostic, treatment, age, monthly_income):
    """Return a detailed bill after validating charges and applying concession."""
    charges = [consultation, diagnostic, treatment]
    if any(charge < 0 for charge in charges):
        raise ValueError("Charges cannot be negative.")

    if sum(charges) <= 0:
        raise ValueError("At least one charge must be greater than zero.")

    if age < 0 or monthly_income < 0:
        raise ValueError("Age and income cannot be negative.")

    subtotal = calculate_subtotal(consultation, diagnostic, treatment)
    concession_percent, reason = determine_concession(age, monthly_income)
    concession_amount = subtotal * concession_percent / 100
    final_bill = subtotal - concession_amount

    if concession_amount > subtotal:
        raise ValueError("Concession cannot exceed the bill amount.")

    return {
        "consultation": consultation,
        "diagnostic": diagnostic,
        "treatment": treatment,
