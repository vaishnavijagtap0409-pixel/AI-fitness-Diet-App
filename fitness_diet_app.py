# ----------------------------------------------------------
# AI Fitness & Diet Recommendation App
# Developed by: Vaishnavi Jagtap (Mini Project)
# ----------------------------------------------------------

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------- APP TITLE -----------------------------
st.set_page_config(page_title="AI Fitness & Diet Recommendation App", page_icon="💪")
st.title("💪 AI Fitness & Diet Recommendation App")
st.write("Get your personalized workout and diet plan instantly using AI-based recommendations!")

# ------------------- USER INPUT SECTION --------------------
st.header("👤 Enter Your Details")

age = st.number_input("Age (years):", min_value=10, max_value=100, step=1)
gender = st.selectbox("Gender:", ["Male", "Female"])
height = st.number_input("Height (cm):", min_value=100.0, max_value=250.0, step=1.0)
weight = st.number_input("Weight (kg):", min_value=20.0, max_value=200.0, step=1.0)
activity = st.selectbox("Activity Level:", ["Low", "Medium", "High"])
goal = st.selectbox("Your Goal:", ["Lose Weight", "Gain Weight", "Stay Fit"])

# ------------------- CALCULATIONS --------------------------
if height > 0 and weight > 0:
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    if gender == "Male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    # Adjust BMR based on activity
    if activity == "Low":
        bmr *= 1.2
    elif activity == "Medium":
        bmr *= 1.55
    else:
        bmr *= 1.9

    st.subheader("📊 Your Health Summary:")
    st.write(f"**BMI:** {bmi:.2f}")
    st.write(f"**Daily Calorie Need:** {bmr:.0f} kcal")

    # BMI Status
    if bmi < 18.5:
        st.info("You're Underweight. You should focus on gaining healthy weight.")
    elif 18.5 <= bmi <= 24.9:
        st.success("You have a Normal BMI. Keep maintaining your fitness!")
    elif 25 <= bmi <= 29.9:
        st.warning("You're Overweight. A balanced diet and exercise can help reduce weight.")
    else:
        st.error("You are Obese. Consult a nutritionist and follow a structured diet plan.")

    # ------------------- RECOMMENDATION LOGIC ----------------
    st.header("🤖 AI Recommendation Result")

    # Diet & Workout based on Goal
    if goal == "Lose Weight":
        calorie_goal = bmr - 500
        st.subheader("🥗 Diet Plan for Weight Loss:")
        st.markdown("""
        - **Breakfast:** Oats + Fruits + Green Tea  
        - **Lunch:** Brown Rice + Boiled Vegetables + Salad  
        - **Snack:** Nuts + Black Coffee  
        - **Dinner:** Soup + Grilled Paneer/Tofu
        """)
        st.subheader("🏃 Workout Plan:")
        st.markdown("""
        - Cardio 30 mins (5 days/week)  
        - Yoga or Pilates  
        - 10,000 steps daily
        """)
    elif goal == "Gain Weight":
        calorie_goal = bmr + 500
        st.subheader("🍳 Diet Plan for Weight Gain:")
        st.markdown("""
        - **Breakfast:** Eggs + Milk + Oats  
        - **Lunch:** Rice + Chicken/Fish + Vegetables  
        - **Snack:** Protein Shake + Banana  
        - **Dinner:** Paneer + Nuts + Chapati
        """)
        st.subheader("🏋️ Workout Plan:")
        st.markdown("""
        - Strength training (4-5 days/week)  
        - Rest days twice a week  
        - Protein intake after workouts
        """)
    else:
        calorie_goal = bmr
        st.subheader("🥦 Balanced Diet Plan:")
        st.markdown("""
        - **Breakfast:** Poha or Oats + Fruit Juice  
        - **Lunch:** Roti + Dal + Veggies + Curd  
        - **Dinner:** Rice + Curry + Salad  
        - **Snack:** Fruits / Coconut water
        """)
        st.subheader("🤸 Workout Plan:")
        st.markdown("""
        - Light jogging or walking  
        - Weekend sports  
        - Stretching & yoga
        """)

    # ------------------- CALORIE COMPARISON CHART ----------------
    st.subheader("📈 Calorie Recommendation Chart")
    calories = {
        "Your Maintenance Calories": bmr,
        "Target Calories (Goal)": calorie_goal
    }

    fig, ax = plt.subplots()
    ax.bar(calories.keys(), calories.values())
    ax.set_ylabel('Calories (kcal)')
    ax.set_title('Daily Calorie Comparison')
    st.pyplot(fig)

    # ------------------- SUMMARY ----------------
    st.subheader("🧾 Summary")
    st.write(f"**Your Goal:** {goal}")
    st.write(f"**Target Calories per day:** {calorie_goal:.0f} kcal")
    st.write("✅ Follow the plan consistently for 2–4 weeks and track your progress!")

else:
    st.warning("Please enter valid height and weight to calculate your plan.")