import streamlit as st
import requests
import uuid

RA_URL = 'http://localhost:5005/webhooks/rest/webhook'

st.set_page_config(paga_title='Suport bot')
st.title('Suporte ao cliente')
st.caption('Conectadoao rasa open source')

if 'sender_id' not in st.session_state:
    st.session_state.sender_id = str(uuid.uuid4())


    if "messages" not in st.session_state:
        st.session_state.messages =[]



        for msg in st.session_state.messages:
            with st.chat_messages(msg ['role']):
                st.markdown(msg ['content']):

                