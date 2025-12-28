import streamlit as st
import pickle
import pandas as pd
pipe=pickle.load(open('pipe3.pkl','rb'))

teams=['Sunrisers Hyderabad',
 'Mumbai Indians',
 'Royal Challengers Bangalore',
 'Kolkata Knight Riders',
 'Kings XI Punjab',
 'Chennai Super Kings',
 'Rajasthan Royals',
 'Delhi Capitals']

cities=['Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
       'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
       'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
       'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
       'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
       'Sharjah', 'Mohali', 'Bengaluru']

st.title('IPL Win Predictor')

col1, col2=st.columns(2)

with col1:
    batting_team=st.selectbox('Select Batting Team', sorted(teams))

with col2:
    bowling_team=st.selectbox('Select Bowling Team',sorted(teams))

selected_city=st.selectbox('Select Host City',sorted(cities))

target=st.number_input('Enter Target')

col3,col4,col5=st.columns(3)
with col3:
    curr_score=st.number_input('Current Score')

with col4:
    overs=st.number_input('Overs Completed')

with col5:
    wickets=st.number_input('Wickets Out')

if st.button('Predict Probability'):
    runs_left=target-curr_score
    balls_left=120-overs*6
    wickets=10-wickets
    if overs > 0:
        crr = curr_score / overs
    else:
        crr = 0
    if balls_left > 0:
        rrr = (runs_left * 6) / balls_left
    else:
        rrr = 0

    inp=pd.DataFrame({
        'batting_team':[batting_team],
        'bowling_team': [bowling_team],
        'city': [selected_city],
        'left_runs': [runs_left],
        'balls_left': [balls_left],
        'wickets_left': [wickets],
        'total_runs_x': [target],
        'crr': [crr],
        'rrr':[rrr]
    })

    result=pipe.predict_proba(inp)
    loss=result[0][0]
    win=result[0][1]
    st.header(batting_team+"-"+str(round(win*100))+"%")
    st.header(bowling_team + "-" + str(round(loss*100)) + "%")
