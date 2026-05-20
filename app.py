# frontend_code->streamlit
import streamlit as st
from models import llm_prompt

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title('GEMINI DASHBOARD')
st.subheader("where to start")
st.write("this is api application.")

# st.text_input(
#     'first_name',
#     placeholder = "enter your name"
# )

user_input = st.text_area(
    'prompt_input',
    placeholder = "enter your prompt here"

)

if st.button('Send Prompt🏹'):
    if user_input.strip() == '':
        st.warning('Enter valid prompt!!')
    else:
        with st.spinner('Thinking🤔...'):
            answer = llm_prompt(user_input)
              
              # save messages
            st.session_state.messages.append(
                {"user": user_input, "bot": answer}
            )
            st.success('Content Generated!!')
            st.write(answer)
else:
    st.error("something missing here")            


# display chat history
for chat in st.session_state.messages:
    st.write(f"🧑 You: {chat['user']}")
    st.write(f"🤖 AI: {chat['bot']}")


