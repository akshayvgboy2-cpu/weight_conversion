import streamlit as st
st.set_page_config(page_title="weight converter", page_icon=" ", layout="centered")
st.title("  Weight converter")
st.markdown("Convert Weight Between **Kilograms** and **Pounds**")
weight = st.number_input("Enter the weight", min_value=0.0, value=0.0, format="%.2f")
units= st.selectbox("Select the units", ["Kilograms", "Pounds"])

if(units=='kilograms'):
    result = round(weight*2.20, 2)
    st.write(f"weight in kg {result}")
elif(units =='Pounds'):
    result = round(weight*0.45, 2)
    st.write(f"weight in pounds {result}")
else:
    st.write(f'invalid units')
    