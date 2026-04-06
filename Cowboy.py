import streamlit as st
from openai import OpenAI
import time



client = OpenAI(
    api_key= st.secrets['OPENAIKEY']
)
for round_num in range (1,4): 
    debater_A = "Joe Biden"
    debater_B = "Barrack Obama"

    A_prompt = "The worse crime one can commit is killing someone"
    B_prompt = "The worse crime one can commit is trafficking drugs"

    topic = "What is the worse possible crime one can commit?"

    debate_rounds = []

    chat_history_A = [
        {"role": "system", "content": A_prompt},
        {"role": "user", "content": f"Give your opening statement on: {topic}"}
]
    response_A = client.chat.completions.create(model="gpt-4o", messages=chat_history_A)
    message_A = response_A.choices[0].message.content
    chat_history_A.append({"role": "assistant", "content": message_A})

    chat_history_B = [
        {"role": "system", "content": B_prompt},
        {"role": "user", "content": f"Your opponent says: {message_A}. Respond with your opening statement."}
]
    response_B = client.chat.completions.create(model="gpt-4o", messages=chat_history_B)
    message_B = response_B.choices[0].message.content
    chat_history_B.append({"role": "assistant", "content": message_B})

    if round_num == 1:
        st.write('Round 1:')
        chat_history_A.append({
            "role": "user",
            "content": f"Your opponent says: {message_B}. Respond in 3-5 sentences calmly and logically. Do not ever get angry"
        })

        response_A = client.chat.completions.create(model="gpt-4o", messages=chat_history_A)
        message_A = response_A.choices[0].message.content
        chat_history_A.append({"role": "assistant", "content": message_A})
        st.write(f"Joe Biden: {message_A}")


        chat_history_B.append({
            "role": "user",
            "content": f"Your opponent says: {message_A}. Respond in 3-5 sentences clearly and creepily. Sometimes have outbursts of anger."
        })

        response_B = client.chat.completions.create(model="gpt-4o", messages=chat_history_B)
        message_B = response_B.choices[0].message.content
        chat_history_B.append({"role": "assistant", "content": message_B})
        st.write(f"Barack Obama: {message_B}")


    if round_num == 2:
        st.write('Round 2:')
        chat_history_A.append({
            "role": "user",
            "content": f"Your opponent says: {message_B}. Respond in 3-5 sentences calmly and logically. Do not ever get angry"
        })

        response_A = client.chat.completions.create(model="gpt-4o", messages=chat_history_A)
        message_A = response_A.choices[0].message.content
        chat_history_A.append({"role": "assistant", "content": message_A})
        st.write(f"Joe Biden: {message_A}")

        chat_history_B.append({
            "role": "user",
            "content": f"Your opponent says: {message_A}. Respond in 3-5 sentences clearly and creepily. Start getting turbulent."
        })

        response_B = client.chat.completions.create(model="gpt-4o", messages=chat_history_B)
        message_B = response_B.choices[0].message.content
        chat_history_B.append({"role": "assistant", "content": message_B})
        st.write(f"Barack Obama: {message_B}")

    if round_num == 3:
        st.write('Round 3:')
 
        chat_history_A.append({
            "role": "user",
            "content": f"Your opponent says: {message_B}. Respond in 3-5 sentences calmly and logically. Stay forcebily very calm as if you are ragebaiting."
        })

        response_A = client.chat.completions.create(model="gpt-4o", messages=chat_history_A)
        message_A = response_A.choices[0].message.content
        chat_history_A.append({"role": "assistant", "content": message_A})
        st.write(f"Joe Biden: {message_A}")


        chat_history_B.append({
            "role": "user",
            "content": f"Your opponent says: {message_A}. Respond in 3-5 sentences clearly and creepily."
        })

        response_B = client.chat.completions.create(model="gpt-4o", messages=chat_history_B)
        message_B = response_B.choices[0].message.content
        chat_history_B.append({"role": "assistant", "content": message_B})
        st.write(f"Barack Obama: {message_B}")


        chat_history_A.append({
            "role": "user",
            "content": "Give your closing statement in 3-5 sentences, calmly and logically."
        })

        response_A = client.chat.completions.create(model="gpt-4o", messages=chat_history_A)
        closing_A = response_A.choices[0].message.content
        chat_history_A.append({"role": "assistant", "content": closing_A})
        st.write(f"\nJoe Biden (Closing): {closing_A}")

        chat_history_B.append({
            "role": "user",
            "content": "Give your closing statement in 3-5 sentences, clearly and persuasively."
        })

        response_B = client.chat.completions.create(model="gpt-4o", messages=chat_history_B)
        closing_B = response_B.choices[0].message.content
        chat_history_B.append({"role": "assistant", "content": closing_B})
        st.write(f"Barack Obama (Closing): {closing_B}")

option = st.selectbox('do you wish to see another debate?', ['yes', 'no'])
if option == 'yes':
    exec(open(__file__).read())
else:
    st.write('goodbye')
    st.stop()