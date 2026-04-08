import streamlit as st
import datetime
import csv
import os

# 1. Setup the Page
st.set_page_config(page_title="Pro Fitness Tracker", page_icon="💪", layout="wide")

st.title("💪 Pro Fitness & Health Tracker")
st.write("Log your daily workouts, track your weight, and crush your fitness goals.")

# 2. Database Setup
DB_FILE = "fitness_database.csv"

# Create the database file if it doesn't exist
if not os.path.exists(DB_FILE):
    with open(DB_FILE, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # These are our columns. Notice we are tracking weight and waist measurements!
        writer.writerow(["Date", "Workout_Type", "Duration_mins", "Calories_Burned", "Weight_kg", "Waist_cm", "Notes"])

# 3. Create Website Tabs
tab1, tab2 = st.tabs(["🏋️ Log Activity", "📈 View Progress"])

# --- TAB 1: DATA ENTRY FORM ---
with tab1:
    st.subheader("Add a New Entry")
    
    with st.form("fitness_form", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            date = st.date_input("Date", datetime.date.today())
            workout_type = st.selectbox("Workout Type", ["Cardio (Running/Cycling)", "Strength Training", "HIIT / Fat Burn", "Yoga/Stretching", "Rest Day"])
            
        with col2:
            duration = st.number_input("Duration (minutes)", min_value=0, max_value=300, value=30)
            calories = st.number_input("Est. Calories Burned", min_value=0, max_value=2000, value=0)
            
        with col3:
            weight = st.number_input("Current Weight (kg)", min_value=30.0, max_value=200.0, value=70.0, step=0.1)
            waist = st.number_input("Waist Measurement (cm)", min_value=40.0, max_value=150.0, value=80.0, step=0.5)
            
        notes = st.text_input("How did you feel? (e.g., Felt strong, pushed hard)")
        
        submitted = st.form_submit_button("💾 Save Entry")
        
        if submitted:
            # Save the data permanently to the CSV file
            with open(DB_FILE, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow([date, workout_type, duration, calories, weight, waist, notes])
                
            st.success("Awesome job! Your workout and stats have been securely saved to the database.")

# --- TAB 2: PROGRESS DASHBOARD ---
with tab2:
    st.subheader("My Fitness History")
    
    try:
        with open(DB_FILE, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            data_list = list(reader)
            
        if len(data_list) == 0:
            st.info("No entries yet. Time to get moving and log your first workout!")
        else:
            # Display the raw data
            st.dataframe(data_list, use_container_width=True)
            
            # Count total workouts for a quick stat
            total_workouts = len([row for row in data_list if row["Workout_Type"] != "Rest Day"])
            st.metric(label="Total Workouts Logged", value=total_workouts)
            
    except Exception as e:
        st.error(f"Could not load the database file. Error: {e}")