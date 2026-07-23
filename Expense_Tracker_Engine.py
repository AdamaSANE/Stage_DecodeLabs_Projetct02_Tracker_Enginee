# =====================================================================
# STATE INITIALIZATION
# "total" is declared outside the loop to preserve financial memory.
# =====================================================================
total = 0 

print("--- DecodeLabs Expense Tracker Engine ---")
print("Enter expense amounts. Type 'quit' to halt execution.\n")

# =====================================================================
# THE ENGINE (CONTINUOUS AUDIT LOOP)
# =====================================================================
while True:
    # 1. INPUT: Receiving raw, unstructured string data
    user_input = input("Enter expense amount: ")
    
    # 2. THE KILL SWITCH: Gracefully intercepting sentinel value
    if user_input.strip().lower() == 'quit':
        print("\n[A WARNING: EXECUTION HALTED VIA SENTINEL]")
        break
        
    # 3. DIGITAL POKA-YOKE: Defensive type safety check
    try:
        # Transformation mechanism: String to Integer conversion
        new_expense = int(user_input)
        
        # Accumulator pattern: State(new) = State(old) + Input
        total += new_expense
        
    except ValueError:
        # Preventative barrier against corrupted data (e.g., entering words)
        print("Invalid Data. Please enter a valid integer or 'quit'.")

# =====================================================================
# OUTPUT PRESENTATION
# Decoupling backend calculation logic from final display matrix
# =====================================================================
print("=" * 41)
print(f"FINAL TOTAL: ${total}.00")
print("=" * 41)