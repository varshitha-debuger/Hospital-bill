# Hospital-bill
Hospital Billing and Patient Classification
Student Details
- Name: Juturi Varshitha
- Roll Number: N26V01A0407
- Branch: CSE
- Section: Section-5
- Case Study: Hospital Billing and Patient Classification
1. Problem Statement
Hospitals need to calculate patient bills by combining consultation, diagnostic, and treatment charges. Conditional concessions must be applied according to eligibility rules, billing constraints must be validated, and each patient must be classified according to the amount paid. This project develops a Python program to process multiple patients and display their bill details, outstanding balance, and payment classification.
2. Objectives
1. Accept consultation, diagnostic, and treatment charges.
2. Calculate the total bill amount.
3. Apply conditional concessions based on patient eligibility.
4. Validate charges, patient details, and payment amounts.
5. Calculate the final payable amount and outstanding balance.
6. Classify each patient's payment as Paid, Partially Paid, or Unpaid.
7. Process billing details for multiple patients.
3. Assumptions and Sample Policy
Important: The case-study prompt does not provide exact concession percentages, income limits, or payment-classification thresholds. The following are sample academic assumptions created to make the program executable. They are not official hospital rules. Replace them if your instructor supplies a specific policy.
Charge categories
- Consultation charges: amount entered by the user.
- Diagnostic charges: amount entered by the user.
- Treatment charges: amount entered by the user.
- Subtotal = consultation + diagnostic + treatment.
Conditional concession policy
Condition	Sample concession
Age 60 years or above	10%
Monthly family income Rs. 15,000 or below	15%
No qualifying condition	0%


- Only the highest eligible concession is applied; concessions are not added together.
- The maximum concession is capped at 20%.
- Concession is calculated on the subtotal.
- The final bill is subtotal minus concession.
Payment classification policy
Payment condition	Classification
Amount paid equals final bill	Paid
Amount paid is greater than zero but less than final bill	Partially Paid
Amount paid is zero	Unpaid


Billing constraints
- Charges cannot be negative.
- At least one charge must be greater than zero.
- Age and income cannot be negative.
- Payment cannot be negative.
- Payment cannot exceed the final bill.
- Monetary values are displayed in Indian rupees (Rs.).
- Each patient is processed separately.
4. Algorithm
1. Start.
2. Read the number of patients.
3. Repeat for each patient:
   - Read patient name, age, and monthly family income.
   - Read consultation, diagnostic, and treatment charges.
   - Validate that charges are non-negative and at least one charge is positive.
   - Calculate the subtotal.
   - Check concession eligibility.
   - Apply the highest eligible concession and calculate the final bill.
   - Read the amount paid.
   - Validate that payment is between zero and the final bill.
   - Calculate the outstanding balance.
   - Classify the account as Paid, Partially Paid, or Unpaid.
   - Display the bill and payment details.
4. Display completion message.
5. Stop.
5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Enter number of patients/]
    B --> C[/Enter patient details and charges/]
    C --> D{Charges valid?}
    D -- No --> E[Display billing error]
    E --> C
    D -- Yes --> F[Calculate subtotal]
    F --> G[Check concession eligibility]
    G --> H[Apply eligible concession]
    H --> I[Calculate final bill]
    I --> J[/Enter amount paid/]
    J --> K{Payment valid?}
    K -- No --> L[Display payment error]
    L --> J
    K -- Yes --> M[Calculate outstanding balance]
    M --> N{Amount paid equals bill?}
    N -- Yes --> O[Classify as Paid]
    N -- No --> P{Amount paid greater than zero?}
    P -- Yes --> Q[Classify as Partially Paid]
    P -- No --> R[Classify as Unpaid]
    O --> S[Display bill and classification]
    Q --> S
    R --> S
    S --> T{More patients?}
    T -- Yes --> C
    T -- No --> U([Stop])
```
6. Pseudocode
START
    READ patient_count

    FOR each patient
        READ patient_name
        READ age
        READ monthly_income
        READ consultation_charge
        READ diagnostic_charge
        READ treatment_charge

        IF any charge is negative OR all charges are zero
            DISPLAY billing error
            CONTINUE to next patient
        END IF

        subtotal = consultation_charge
                   + diagnostic_charge
                   + treatment_charge

        concession_percent = 0

        IF age >= 60
            concession_percent = 10
        END IF

        IF monthly_income <= 15000
            concession_percent = maximum(concession_percent, 15)
        END IF

        IF concession_percent > 20
            concession_percent = 20
        END IF

        concession = subtotal * concession_percent / 100
        final_bill = subtotal - concession

        READ amount_paid

        WHILE amount_paid < 0 OR amount_paid > final_bill
            DISPLAY payment validation error
            READ amount_paid
        END WHILE

        balance = final_bill - amount_paid

        IF amount_paid = final_bill
            status = "Paid"
        ELSE IF amount_paid > 0
            status = "Partially Paid"
        ELSE
            status = "Unpaid"
        END IF

        DISPLAY bill, concession, balance, and status
    END FOR
STOP
7. Python Source Code
The complete source code is provided in hospital_billing.py.
Python concepts used
- Variables and data types
- Input and output statements
- Arithmetic operators
- Conditional statements (if, elif, else)
- Loops (for and while)
- Functions
- Lists and dictionaries
- Exception handling (try and except)
- String formatting
No external Python packages are required.
8. How to Run
1. Install Python 3.
2. Open a terminal in the project folder.
3. Execute:
python hospital_billing.py
4. Enter the number of patients.
5. Enter each patient's details and charge amounts.
6. Enter the payment made by each patient.
7. View the final bill, balance, and payment classification.
9. Test Cases
The expected results below use the sample policy stated in Section 3.
Test	Inputs	Expected result
1	Charges 500 + 300 + 1200; age 35; income Rs. 30,000; paid Rs. 2,000	Bill Rs. 2,000; Paid
2	Charges 500 + 500 + 1,000; age 65; income Rs. 30,000; paid Rs. 500	10% concession; bill Rs. 1,800; Partially Paid
3	Charges 400 + 600 + 1,000; age 30; income Rs. 12,000; paid Rs. 0	15% concession; bill Rs. 1,700; Unpaid
4	Charges 500 + 500 + 1,000; age 65; income Rs. 10,000; paid Rs. 1,600	Highest concession 15%; bill Rs. 1,700; Partially Paid
5	All charges are zero	Reject: at least one charge must be positive
6	Any charge is negative	Reject negative charge
7	Payment exceeds final bill	Reject payment and ask again


Sample calculation
Patient details:
- Age: 65 years
- Monthly family income: Rs. 30,000
- Consultation: Rs. 500
- Diagnostic: Rs. 300
- Treatment: Rs. 1,200
- Amount paid: Rs. 1,000
Calculation:
- Subtotal = 500 + 300 + 1,200 = Rs. 2,000
- Senior concession = 10% of Rs. 2,000 = Rs. 200
- Final bill = Rs. 2,000 − Rs. 200 = Rs. 1,800
- Amount paid = Rs. 1,000
- Outstanding balance = Rs. 1,800 − Rs. 1,000 = Rs. 800
- Classification = Partially Paid
10. Sample Output
====================================================
HOSPITAL BILLING AND PATIENT CLASSIFICATION
Illustrative academic policy - not actual hospital rates
====================================================
Enter number of patients: 1

Processing patient 1 of 1

PATIENT BILLING DETAILS
Enter patient name: Anil
Enter patient age: 65
Enter monthly family income (Rs.): 30000

Enter charge details:
Consultation charges (Rs.): 500
Diagnostic charges (Rs.): 300
Treatment charges (Rs.): 1200

BILL SUMMARY
---------------------------------------------
Patient name          : Anil
Consultation charges  : Rs. 500.00
Diagnostic charges    : Rs. 300.00
Treatment charges     : Rs. 1200.00
Subtotal              : Rs. 2000.00
Concession             : 10.0%
Concession reason      : Senior citizen concession
Concession amount      : Rs. 200.00
Final bill             : Rs. 1800.00
Enter amount paid (Rs.): 1000
Amount paid            : Rs. 1000.00
Outstanding balance    : Rs. 800.00
Payment classification : Partially Paid

All patient billing records have been processed.
Thank you.
11. Conclusion
The Hospital Billing and Patient Classification program calculates consultation, diagnostic, and treatment charges, applies conditional concessions, validates billing and payment constraints, and classifies patient accounts according to the configured payment policy. It demonstrates the use of fundamental Python concepts to solve a practical billing problem.
12. Repository Structure
Hospital-Billing-Patient-Classification/
|
|-- hospital_billing.py
|-- README.md
