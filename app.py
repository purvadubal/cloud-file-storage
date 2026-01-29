import streamlit as st
import os

st.title("Cloud File Storage System")

# Create uploads folder if not exists
if not os.path.exists("uploads"):
    os.mkdir("uploads")

# Upload file
uploaded_file = st.file_uploader("Upload your file")

if uploaded_file:
    with open(os.path.join("uploads", uploaded_file.name), "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success("File uploaded successfully!")

# Display stored files
st.subheader("Stored Files")
files = os.listdir("uploads")

if files:
    for file in files:
        st.write(file)
else:
    st.write("No files uploaded yet.")
