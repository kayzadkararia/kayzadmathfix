import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# 1. UI Setup
st.set_page_config(page_title="MathFix Forensic Auditor", layout="centered")
st.title("🔍 MathFix: Forensic Auditor")
st.subheader("Grade 7 Math Audit")

# 2. Sidebar for API Key
with st.sidebar:
    api_key = st.text_input("Enter Gemini API Key", type="password")
    st.info("Get your key at aistudio.google.com")

# 3. File Uploader
uploaded_file = st.file_uploader("Upload or Take a Photo of Math Work", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display the image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Work", use_container_width=True)
    
    if st.button("RUN FORENSIC AUDIT"):
        if not api_key:
            st.error("Please enter your API Key in the sidebar!")
        else:
            try:
                # 4. Configure Gemini
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-1.5-flash')
                
                with st.spinner("Auditing for Value Leaks..."):
                    # 5. The Audit Prompt
                    prompt = """
                    Act as a strict Grade 7 Math Auditor. 
                    1. Analyze this handwriting.
                    2. Spot the 'Value Leak': Find sign errors (+/-) or calculation slips.
                    3. Calculate 'Careless Tax': Marks lost for non-conceptual errors.
                    4. Give a 'Forensic Fix': One tip to prevent this mistake.
                    FORMAT: Use Bold headings and bullet points.
                    """
                    
                    response = model.generate_content([prompt, image])
                    
                    # 6. Display Result
                    st.markdown("---")
                    st.markdown("### 📋 AUDIT REPORT")
                    st.markdown(response.text)
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Instructions for first-time use
else:
    st.write("Please upload a photo of your math solution to begin the audit.")
