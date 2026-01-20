# Import required libraries
import streamlit as st
from dotenv import load_dotenv
import os
from PIL import Image
import base64
from openai import OpenAI

# Load API key
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to get AI response about the food image
def get_openai_response(image_base64, prompt):
    """Send image to OpenAI and get calorie information"""
    try:
        response = client.responses.create(
            model="gpt-4o",
            input=[{
                "role": "user",
                "content": [
                    {"type": "input_text", "text": f"{prompt}"},
                    {
                        "type": "input_image",
                        "image_url": f"data:image/jpeg;base64,{image_base64}",
                        
                    },
                ],
            }],
        )
        return response.output_text
    except Exception as e:
        return f"Error: {str(e)}"

# Convert uploaded image to base64
def prepare_image(uploaded_file):
    if uploaded_file is not None:
        image_bytes = uploaded_file.getvalue()
        return base64.b64encode(image_bytes).decode("utf-8")
    return None

# Main web app
def main():
    st.set_page_config(page_title="Calorie Advisor", page_icon="🍽️")

    st.title("🍽️ Calorie Advisor")
    st.write("Upload a photo of your food to get calorie information!")

    uploaded_file = st.file_uploader(
        "Upload your food image (jpg, jpeg, or png)",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Your Food Image", use_container_width=True)

        if st.button("Calculate Calories"):
            with st.spinner("Analyzing your food..."):
                prompt = """
                Please analyze this food image and provide:
                1. List each food item and its calories
                2. Total calories
                3. Simple health advice

                Format like this:
                FOOD ITEMS:
                1. [Food Item] - [Calories]
                2. [Food Item] - [Calories]

                TOTAL CALORIES: [Number]

                HEALTH TIPS:
                • [Tip 1]
                • [Tip 2]
                """

                image_base64 = prepare_image(uploaded_file)

                if image_base64:
                    response = get_openai_response(image_base64, prompt)
                    st.success("Analysis Complete!")
                    st.write(response)
                else:
                    st.error("Please upload an image first!")

if __name__ == "__main__":
    main()
