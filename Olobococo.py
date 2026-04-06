import streamlit as st
st.title('Mythical Creature profil builder')
st.header('Design your own legendary being')
with st.form("creature form"):
    col1, col2 = st.columns(2)
    with col1: 
        st.text_input('Creature name')
        st.text_input('World of Origin')
    with col2:
        ok = st.selectbox('Pick one:', ['Dragon', 'Spirit', 'Robot', 'Alien', 'Unknown'])
        st.radio("Personality type", ['Agressive', 'Calm', 'Mysterious', 'Chaotic'])
        st.text_input('Lifespan(years)')
    why = st.selectbox('Select Special Ability', ['Fire control', 'Mind control', 'Teleportation', 'Invisibility', 'Super Strength']) 
    st.text_input('Write a backstory')
    ah = st.checkbox('Include a weakness')
    variable = st.form_submit_button('Enter your creation')