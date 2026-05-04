import time

def rasi_monitor(repeater_loads):
    """
    Simulates the RASI algorithm collecting data from 4 repeaters.
    """
    print("\n" + "="*45)
    print("   RASI NETWORK MONITOR: 4-NODE TOPOLOGY")
    print("="*45)
    for name, load in repeater_loads.items():
        print(f"[FETCHING] {name} Status: {load} active users.")
        time.sleep(0.3)
    return repeater_loads

def least_load_decision(repeater_loads, threshold=4):
    """
    Identifies the most overloaded repeater and finds the best 
    alternative with the absolute minimum load.
    """
    # Find the most loaded and least loaded repeaters
    max_rep = max(repeater_loads, key=repeater_loads.get)
    min_rep = min(repeater_loads, key=repeater_loads.get)
    
    max_val = repeater_loads[max_rep]
    min_val = repeater_loads[min_rep]

    if max_val > threshold:
        print(f"\n[ALERT] Overload detected on {max_rep} ({max_val} users)!")
        print(f"[ANALYSIS] {min_rep} has the lowest congestion ({min_val} users).")
        print(f"[DECISION] REASSIGN 1 USER: {max_rep} -> {min_rep}")
        return max_rep, min_rep
    else:
        print("\n[SUCCESS] Network is balanced. No reassignment required.")
        return None, None

# --- DYNAMIC USER INPUT ---
print("Enter current user counts from Cisco Packet Tracer:")
load_a = int(input("Users on Repeater A: "))
load_b = int(input("Users on Repeater B: "))
load_c = int(input("Users on Repeater C: "))
load_d = int(input("Users on Repeater D: "))

current_state = {
    "Repeater_A": load_a,
    "Repeater_B": load_b,
    "Repeater_C": load_c,
    "Repeater_D": load_d
}

# 1. Run RASI
status = rasi_monitor(current_state)

# 2. Run Least Load Logic
source, target = least_load_decision(status)

if source:
    print("\n" + "*"*45)
    print(f"ACTION: Manually move 1 PC in CPT from {source} to {target}.")
    print("*"*45)