# import streamlit as st

# def footer_home():
#     logo_url="E:/Ai/AttendX/src/components/Kaif_Profile_picture.jpg"

#     st.markdown(f"""
#         <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
#         <p> Created with ❤️ by </p>
#         <img src='{logo_url}' style='max-height:100px' />
#         </div>

    
#     """, unsafe_allow_html=True)


import base64
import streamlit as st


def get_base64_image(image_path):
  with open(image_path, "rb") as img_file:
    return base64.b64encode(img_file.read()).decode()


def footer_home():
  logo_path = "src/components/Kaif_Profile_picture.jpg"
  base64_img = get_base64_image(logo_path)

  st.markdown(
      f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color: white;"> Created with ❤️ by </p>
        <img src='data:image/jpeg;base64,{base64_img}' style='max-height:50px; border-radius:50%;' />
        </div>
    """,
      unsafe_allow_html=True,
  )

def footer_dashboard():
  logo_path = "src/components/Kaif_Profile_picture.jpg"
  base64_img = get_base64_image(logo_path)

  st.markdown(
      f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:black;"> Created with ❤️ by </p>
        <img src='data:image/jpeg;base64,{base64_img}' style='max-height:50px; border-radius:50%;' />
        </div>
    """,
      unsafe_allow_html=True,
  )