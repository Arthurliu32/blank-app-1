from openai import OpenAI
import streamlit as st
from http import client

client = OpenAI(
    api_key= st.secrets['OPENAIKEY']
)
# 2
st.write('hello there, welcome to the Pokedex!')
time.sleep(1)
st.write('What do you wish to do?')
st.write('1. View generated Pokedex entires')
st.write('2. Create new pokedex entry')
st.write('3. leave')
while True:
    option = st.selectbox('Make your decision', [1,2,3])
    if option == 1:
        st.write('You have no pokedex entry')
        st.write('What would you like to do?')
        st.write('1. View generated Pokedex entires')
        st.write('2. Create new pokedex entry')
        option = st.selectbox('Make your decision', [1,2,3])
    if option == 2:
        name = st.text_input('input the name of your pokemon')
        st.write('created!')
        user_prompt = f"""Based on the name of the pokemon that the user chose in {name}, create a pokemon with that name, include its name, a 4 digit ID number, stats which includes HP that goes from 1 to 15, attack value, defense value and speed value. Give it a description, a gender a category so type of creature, a list of ability, its type, so is it water, fire, earth, dragon... a list of its weaknesses and what it evolve to. Save each pokemon into a dictionary. Only answer in Json format, with this specific format:
        {
            "pokemon":{}
            "name":{}
            "4 digit ID number":{}
            "States":{
                "HP":{}
                "Attack":{}
                "Defense":{}
                "Speed":{}
            }
        }
    """

    response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": user_prompt}
    ]
)
    if option == 3:
        st.write('goodbye')
        break

    else: 
        st.write('Invalid input, please try again')
        option = st.selectbox('Make your decision', [1,2,3])