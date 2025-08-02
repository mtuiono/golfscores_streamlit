import streamlit as st
import pandas as pd # For storing and managing golf scores

st.title("Golf Score Tracker")

# Initialize an empty DataFrame to store golf scores (or load from a CSV/database)
if 'scores_df' not in st.session_state:
    st.session_state['scores_df'] = pd.DataFrame(columns=["Player", "Date", "Course", "Score", "Putts"]) 

# Sidebar for inputting new scores
with st.sidebar:
    st.header("Enter New Score")
    player_name = st.text_input("Player Name")
    score_date = st.date_input("Date Played")
    course_name = st.text_input("Course Name")
    score = st.number_input("Score", min_value=0)
    putts = st.number_input("Number of Putts", min_value=0)

    if st.button("Add Score"):
        new_score = pd.DataFrame([{
            "Player": player_name, 
            "Date": score_date, 
            "Course": course_name, 
            "Score": score, 
            "Putts": putts
        }])
        st.session_state['scores_df'] = pd.concat([st.session_state['scores_df'], new_score], ignore_index=True)
        st.success("Score added successfully!")

# Display the golf scores
st.header("All Scores")
st.dataframe(st.session_state['scores_df'])

# Basic analysis (e.g., average score per player)
if not st.session_state['scores_df'].empty:
    st.header("Average Score by Player")
    avg_scores = st.session_state['scores_df'].groupby("Player")["Score"].mean().reset_index()
    st.dataframe(avg_scores)
