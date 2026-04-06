import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key= st.secrets['OPENAIKEY']
)
# This code creates an email for the user by asking it who the recipient is and how they want the mail to be.
st.text('Welcome to the emailer email emailer, we create emails so you dont have to!!!!!!')
name = st.text_input('First, tell me your name')
recipient = st.text_input('Good now tell me the recipient name')
style = st.text_input('Alright now what writing style do you want the email to be in? Casual, angry, formal, immature, or sassy?')
topic = st.text_input('Alright now please tell me what you want to tell your friend about')
request = st.text_input('Finally please tell me if you have any specific requests')
    variable = st.form_submit_button('Generate email')
user_prompt = f"First say: From: {name} to: {recipient} subject: {topic}. Then, write 'mail:', skip a line, and write an email adressing the name in {recipient}, about the topic the user chose in {topic} and in the style chosen in {style}. Pretend to be the name the user chose in {name}. In take account any specific request about the mail the user put in {request}"


response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": user_prompt}
    ]
)

print(response.choices[0].message.content)