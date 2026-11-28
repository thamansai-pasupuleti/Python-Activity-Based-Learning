
# CASE STUDY 01: PROGRESSIVE ELECTRICITY BILLING

print("========================================")
print("       ELECTRICITY BILLING SYSTEM")
print("========================================")

# Fixed billing details
fixed_charge = 75
surcharge_rate = 0.05
rebate_rate = 0.05
increase_limit = 30

# Get number of months
number_of_months = int(input("Enter number of months: "))

while number_of_months <= 0:
    print("Number of months must be positive.")
    number_of_months = int(input("Enter number of months: "))

# Lists to store monthly information
monthly_units = []
monthly_bills = []

# Process each month
for month in range(1, number_of_months + 1):

    print("\n---------- MONTH", month, "----------")

    units = int(input("Enter electricity units consumed: "))

    while units < 0:
        print("Units cannot be negative.")
        units = int(input("Enter electricity units again: "))

    # Calculate energy charge using progressive slabs
    if units <= 100:
        energy_charge = units * 1.50

    elif units <= 200:
        energy_charge = (100 * 1.50) + ((units - 100) * 2.50)

    elif units <= 500:
        energy_charge = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)

    else:
        energy_charge = (100 * 1.50) + (100 * 2.50) + (300 * 4.00) + ((units - 500) * 6.00)

    # Calculate surcharge
    surcharge = energy_charge * surcharge_rate

    # Calculate rebate
    if units <= 100:
        rebate = energy_charge * rebate_rate
    else:
        rebate = 0

    # Calculate final bill
    total_bill = energy_charge + fixed_charge + surcharge - rebate

    # Store monthly data
    monthly_units.append(units)
    monthly_bills.append(total_bill)

    # Display monthly bill
    print("\nEnergy Charge : Rs.", round(energy_charge, 2))
    print("Fixed Charge  : Rs.", fixed_charge)
    print("Surcharge     : Rs.", round(surcharge, 2))
    print("Rebate        : Rs.", round(rebate, 2))
    print("Total Bill    : Rs.", round(total_bill, 2))

# Compare bills across months
print("\n========================================")
print("          MONTHLY BILL ANALYSIS")
print("========================================")

for i in range(1, number_of_months):

    previous_bill = monthly_bills[i - 1]
    current_bill = monthly_bills[i]

    increase = ((current_bill - previous_bill) / previous_bill) * 100

    print("\nMonth", i + 1, "compared with Month", i)

    if increase > increase_limit:
        print("WARNING: Unusual increase detected!")
        print("Bill increased by", round(increase, 2), "%")

    elif increase > 0:
        print("Bill increased by", round(increase, 2), "%")

    elif increase < 0:
        print("Bill decreased by", round(abs(increase), 2), "%")

    else:
        print("No change in electricity bill.")

# Final summary
print("\n========================================")
print("             FINAL SUMMARY")
print("========================================")

for i in range(number_of_months):
    print("Month", i + 1,
          "| Units:", monthly_units[i],
          "| Bill: Rs.", round(monthly_bills[i], 2))

print("\nElectricity billing analysis completed!")
