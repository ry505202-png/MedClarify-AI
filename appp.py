import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- CONFIGURATION ---
# Replace with your actual API Key from Google AI Studio
GENAI_API_KEY = "AIzaSyCzYmctwUIXuo8e__-fa1ja31pCMNWs8CY"
genai.configure(api_key=GENAI_API_KEY)

# Initialize the model (Gemini 1.5 Flash is fastest for OCR)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- UI SETUP ---
st.set_page_config(page_title="MedClarify AI", page_icon="💊")
st.title("🏥 MedClarify AI")
st.markdown("### *Bridging the Gap between Innovation & Health Literacy*")
st.info("Upload a handwritten prescription to decode medicines and get simple instructions.")

# --- FILE UPLOADER ---
uploaded_file = st.file_uploader("Choose a prescription image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Prescription", use_container_width=True)
    
    # Target Language Selection (Innovation: Health Literacy)
    language = st.selectbox("Select your preferred language for explanation:", ["Hindi", "English", "Gujarati", "Punjabi"])

    if st.button("Decode Prescription"):
        with st.spinner("AI is analyzing handwriting and medical terms..."):
            try:
                # The Prompt: This is the "AI Intelligence" layer
                prompt = f"""
                Analyze this medical prescription image. 
                1. Identify all medicine names.
                2. For each medicine, explain its purpose in 1 very simple sentence (e.g., 'For fever').
                3. Provide clear dosage instructions.
                4. Translate the entire explanation into {language}.
                Format the output as a clean table or bullet points.
                If the text is unreadable, please warn the user to consult their pharmacist.
                """
                
                # Send image and prompt to Gemini
                response = model.generate_content([prompt, image])
                
                # --- RESULTS ---
                st.success("Analysis Complete!")
                st.subheader("📋 Simplified Medical Guide")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Error: {e}")

st.divider()
st.caption("Disclaimer: This tool is for educational purposes and health literacy. Always verify with a certified medical professional.")