import streamlit as st

st.title('Computer Vision with Streamlit')

# This is the UI component for the upload box
uploadedFile = st.file_uploader('Choose image', type=['jpg', 'jpeg'])

if uploadedFile:
    # Streamlit can display the uploaded file directly without Pillow!
    st.image(uploadedFile, caption='Uploaded image')

    if st.button('Analyze image'):
        # This is a mock UI response
        st.info("UI is working! (Analysis functionality is disabled)")


