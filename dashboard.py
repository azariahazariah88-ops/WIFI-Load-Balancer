import streamlit as st
import time
import pandas as pd

# Page Config
st.set_page_config(page_title="Wi-Fi Load Balancer", layout="wide")

# Custom CSS for automatic scrolling effect
st.markdown("""
    <style>
    html { scroll-behavior: smooth; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌐 Dynamic Wi-Fi Load Balancing System")
st.markdown("---")

# --- SIDEBAR INPUTS ---
st.sidebar.header("Input Current Network Load")
load_a = st.sidebar.number_input("Users on Repeater A", min_value=0, value=3)
load_b = st.sidebar.number_input("Users on Repeater B", min_value=0, value=5)
load_c = st.sidebar.number_input("Users on Repeater C", min_value=0, value=2)
load_d = st.sidebar.number_input("Users on Repeater D", min_value=0, value=2)

current_loads = {"Rep A": load_a, "Rep B": load_b, "Rep C": load_c, "Rep D": load_d}
total_users = sum(current_loads.values())
target_per_node = total_users // 4

# --- SCENE 1: THE PROBLEM ---
st.header("🎬 Scene 1: Present Network Scenario")
col1, col2 = st.columns([1, 1])

with col1:
    st.write(f"### Current Distribution (Total Users: {total_users})")
    df = pd.DataFrame(current_loads.items(), columns=["Repeater", "Users"])
    st.table(df)

with col2:
    st.write("### Load Visualization")
    st.bar_chart(df.set_index("Repeater"))

# Identify if rebalancing is needed
max_rep = max(current_loads, key=current_loads.get)
needs_balancing = current_loads[max_rep] > target_per_node

if needs_balancing:
    st.error(f"⚠️ ALERT: {max_rep} is overloaded. Target is {target_per_node} users per node.")
else:
    st.success("✅ Network is perfectly balanced.")

# --- SCENE 2: THE ALGORITHM ---
if st.button("🚀 Run RASI & Least Load Algorithm"):
    st.markdown("<div id='solution'></div>", unsafe_allow_html=True) # Anchor for scrolling
    st.markdown("---")
    st.header("🎬 Scene 2: Intelligent Remapping")
    
    with st.status("Analyzing Traffic Status (RASI)...", expanded=True) as status:
        time.sleep(1)
        st.write("Fetching real-time access information...")
        time.sleep(1)
        st.write(f"Calculating Optimal Load (Target: {target_per_node} per node)...")
        
        # Algorithm Logic for 3-node split
        new_loads = {k: target_per_node for k in current_loads}
        # Handle remainder if total users not divisible by 4
        remainder = total_users % 4
        for i, key in enumerate(new_loads):
            if i < remainder:
                new_loads[key] += 1
        
        time.sleep(1)
        status.update(label="Optimization Complete!", state="complete", expanded=False)

    # Automatic "Scroll Down" UI hint
    st.info("💡 Optimization successful. Scroll down for the remapped topology.")
    
    # Show Final Result
    st.subheader("✅ Final Solution: Optimized Network Topology")
    res_col1, res_col2 = st.columns(2)
    
    with res_col1:
        st.success(f"**Strategy:** Distributed users to achieve ~{target_per_node} users per repeater.")
        final_df = pd.DataFrame(new_loads.items(), columns=["Repeater", "Users"])
        st.table(final_df)
        
    with res_col2:
        st.write("### Balanced Load Result")
        st.bar_chart(final_df.set_index("Repeater"))