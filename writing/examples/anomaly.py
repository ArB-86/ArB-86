benign, attacks = 10_000, 100
false_positives = int(benign * 0.05)
true_positives = int(attacks * 0.75)
print("False alarms:", false_positives)
print("Attack alerts:", true_positives)
print(f"Precision: {true_positives/(true_positives+false_positives):.1%}")
