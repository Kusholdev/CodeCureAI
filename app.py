import streamlit as st
from PIL import Image
from api_calling import img_bug_generator
from api_calling import hint_sol_code_generator

st.title("CodeCure AI",anchor=False)
st.divider()


with st.sidebar:
    st.header("Upload Error code Image")
    # upload image
    images=st.file_uploader("Upload image",
                            type=["png","jpg","jpeg"],
                            accept_multiple_files=False)
    
    PIL_Image=[]
#    image uploading part
    if images:
        st.image(images)
        
        pil_img=Image.open(images)
        PIL_Image.append(pil_img)


    #  option
    selected=st.selectbox("Enter what you need",
                          ["Hints","Solution with code"],
                          index=None)
    if selected:
        st.markdown(f"You selected :red[{selected}]")
    pressed= st.button("Debug the code",type="primary")


if pressed:
    if not images:
        st.error("Please select one image")
    if not selected:
        st.error("Please select the options")

    if images and selected:
        with st.container(border=True):
            #issue detect part
            st.markdown("### 🔴 The Issue")
            st.write("Description of the bug goes here...")
            with st.spinner("AI processing the issue"):
                generated_img_text=img_bug_generator(pil_img)
                st.markdown(generated_img_text)
               


        with st.container(border=True):
            #solution or hint part
            st.markdown("### ✅ The Solution")
            st.write("The fixed code or explanation goes here...")
            with st.spinner(f"AI is generating {selected} for you"):
                issue_solve =hint_sol_code_generator(pil_img,selected)
                st.markdown(issue_solve)
