import streamlit as st
from openai import OpenAI


client = OpenAI(
    api_key= st.secrets['OPENAIKEY']
)


# ADD JSON FORMAT

# STORE THE INFO IN A NESTED DICTIONARY
# DONT ADD UNECESSARY SYMBOLS
# MAKE A WHILE TRUE FUNCTION SO THE USER CAN CONTYINUOUSLY USE IT

st.write('Welcome to the Kikipedia! Here you can learn anything you want about how to cook')
st.write('Here are your options:')
st.write('1. how to cut things')
st.write('2. how to boil chicken')
st.write('3. How to heat up things')
st.write('4. How to fry things')
st.write('5. How to decorate a plate')
st.write('6. How to slice meat')
st.write('if you wish to exit, simply type exit')
while True: 
    option = st.text_input('What would you like to read about? If you wish to learn something not included in the 5 pages we have you can mention it too')
    if option == 'exit':
        st.write('goodbye')
        break
    else:
        if option == '1':
            st.write(1)
        if option == '2':
            st.write(2)
        if option == '3':
            st.write(3)
        if option == '4':
            st.write(4)
        if option == '5':
            st.write(5)
        if option == '6':
            st.write(6)
    user_prompt = f"Generate a 5 page wikipedia about cooking, each page for a different topic, key called '1' is how to cut things, key called '2' is how to boil chicken, key called '3' is how to heat up things, key called '4' is how to fry things, key called '5' is how to decorate a plate, and key called '6' is how to slice meat. Based on which key the user chose in {option}, output only the key they chose and not all 5 pages. For each page make sure to include the name of the page, the history of the topic the characteristics of the topic and some trivia with fun facts. if the user chooses a page not included in the 5 pages we have generate a new page for the topic they chose. Make a dictionary of wikipedia pages for cooking consisting of information about everything. Return only a valid json object. No explanations, no markdown, no code blocks"


    response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": user_prompt}
    ]
)


    print(response.choices[0].message.content)


# I extended the project by adding a new page.