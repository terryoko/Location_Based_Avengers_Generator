import streamlit as st
import langchain_helper

st.title("Movie Title and Cast Generator")

location = st.sidebar.selectbox("Popular locations", ("Lagos, Nigeria", "Kaduna, Nigeria", "Texas, United States", "Amsterdam, Netherland", "This is not a location"))

if location:
    response = langchain_helper.gen_movie_name_and_cast(location)
    if "error" in response:
        st.error(response["error"])
    else:
        st.header(response['movie'])
        cast_lines = [ln.strip() for ln in response["cast"].splitlines() if ln.strip()]

        st.write("**Movie Cast**")
        for item in cast_lines:
            st.write(item)
