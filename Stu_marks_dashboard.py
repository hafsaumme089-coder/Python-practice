
import streamlit as st
import pandas as pd

st.title("Student Dashboard")

data = {
    "Subject": ["Python", "DBMS", "AI"],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)

st.dataframe(df)
st.bar_chart(df.set_index("Subject"))
