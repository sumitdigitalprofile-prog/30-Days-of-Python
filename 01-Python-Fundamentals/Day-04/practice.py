balance = 5000

try:
    withdrawal = float(input("Enter withdrawal amount: "))
    if withdrawal <= 0:
        raise ValueError("Withdrawal amount must be greater than zero")
    if withdrawal > balance:
        raise ValueError("Insufficient balance")
except ValueError as e:
    print(f"Error: {e}")
else:
    balance -= withdrawal
    print("Payment successful")
    print(f"Remaining balance: {balance:.2f}")
finally:
    print("Transaction completed")
