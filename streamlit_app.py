import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- APP CONFIG ---
st.set_page_config(page_title="MathFix Forensic Auditor", page_icon="🔍")

st.title("🔍 MathFix: Forensic Audit")
st.write("Upload Shaurya's work to identify 'Value Leaks' and 'Careless Tax'.")

# --- SIDEBAR FOR KEY ---
with st.sidebar:
    api_key = st.text_input("Enter Gemini API Key", type="password")
    st.info("This key is used only for this session.")

# --- UI LAYOUT ---
uploaded_file = st.file_uploader("Take a photo of the math sum...", type=['jpg', 'jpeg', 'png'])

if uploaded_file:
    # Display the image immediately
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Work", use_container_width=True)
    
    if st.button("RUN FORENSIC AUDIT"):
        if not api_key:
            st.error("Please enter your API key in the sidebar first!")
        else:
            try:
                # Initialize the Brain
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-1.5-flash')
                
                with st.spinner("Analyzing signs and calculations..."):
                    # The Prompt
                    prompt = """
                    Act as a strict ICSE Math Auditor. 
                    1. Scan this handwriting for 'Value Leaks' (sign errors, calculation slips).
                    2. Calculate 'Careless Tax' (marks lost for non-conceptual errors).
                    3. Suggest a 3-line 'Forensic Fix' to prevent this next time.
                    Format with Bold Headings.
                    """
                    
                    # The Magic Step (Passing image + text)
                    response = model.generate_content([prompt, image])
                    
                st.success("Audit Complete!")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Brain Error: {e}")
