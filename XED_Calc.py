good1 = input("Enter the name of the first good:")
good2 = input("Enter the name of the second good:")

initial_qd_1 = int(input(f"Enter the initial quantity demanded for {good1}: "))
new_qd_1 = int(input(f"Enter the new quantity demanded for {good1}: "))
delta_qd_1 = new_qd_1 - initial_qd_1
percentage_change_qd_1 = (delta_qd_1 / initial_qd_1) * 100

initial_p_1 = float(input(f"Enter the initial price of {good1}: "))
new_p_1 = float(input(f"Enter the new price of {good1}: "))
delta_p_1 = new_p_1 - initial_p_1
percentage_change_p_1 = (delta_p_1 / initial_p_1) * 100

initial_qd_2 = int(input(f"Enter the initial quantity demanded for {good2}: "))
new_qd_2 = int(input(f"Enter the new quantity demanded for {good2}: "))
delta_qd_2 = new_qd_2 - initial_qd_2
percentage_change_qd_2 = (delta_qd_2 / initial_qd_2) * 100

initial_p_2 = float(input(f"Enter the initial price of {good2}: "))
new_p_2 = float(input(f"Enter the new price of {good2}: "))
delta_p_2 = new_p_2 - initial_p_2
percentage_change_p_2 = (delta_p_2 / initial_p_2) * 100

xed_1 = percentage_change_qd_1 / percentage_change_p_2
xed_2 = percentage_change_qd_2 / percentage_change_p_1

print(f"\nCross Elasticity of Demand for {good1} with respect to {good2}: {xed_1:.2f}")
if xed_1 > 0:
    print(f"{good1} and {good2} are substitutes.")
elif xed_1 < 0:
    print(f"{good1} and {good2} are complements.") 
elif xed_1 == 0:
    print(f"{good1} and {good2} are unrelated.")

print(f"\nCross Elasticity of Demand for {good2} with respect to {good1}: {xed_2:.2f}")
if xed_2 > 0:
    print(f"{good2} and {good1} are substitutes.")
elif xed_2 < 0:
    print(f"{good2} and {good1} are complements.")
elif xed_2 == 0:
    print(f"{good2} and {good1} are unrelated.")