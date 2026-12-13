import os

BUDGET_LIMIT_USD = float(os.getenv("AZURE_BUDGET_LIMIT_USD", "5000"))
CURRENT_SPEND_USD = float(os.getenv("AZURE_CURRENT_SPEND_USD", "3850"))

utilization = (CURRENT_SPEND_USD / BUDGET_LIMIT_USD) * 100
print(f"FinOps Budget Utilization: {utilization:.2f}% (${CURRENT_SPEND_USD:.2f} / ${BUDGET_LIMIT_USD:.2f})")

if utilization >= 85.0:
    print("[ALERT] Budget threshold >= 85% reached. Triggering Azure Monitor Action Group.")
else:
    print("[OK] Spend is within governance threshold.")
