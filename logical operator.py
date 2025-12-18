has_high_income=True
has_high_credit=True
if has_high_income and has_high_credit:#both condition is statisfied must
    print("eligile for loan")


has_high_income=False
has_high_credit=True
if has_high_income or has_high_credit:#one condition is statisfied must
    print("eligile for loan")