import streamlit as st 
import pypickle
model = pypickle.load("placement_model.pkl")
st.title("Placement Prediction ")
CGPS = st.slider("CGPA",1.0,10.0,7.0)
APT = st.slider("aptitude socre",0.0,100.0,75.0)
CS = st.slider("communication silk",0,100,75)
INTREN = st.selectbox("Internship",['No','yes'])
PROJECTS = st.number_input("Project",0)
SUMBIT = st.button("Sumbit",type = "tertiary")

if SUMBIT:
    if INTREN == "Yes":
        ins_v = 1
    else:
        ins_v = 0
    result = model.predict([[CGPS ,APT ,CS ,ins_v ,PROJECTS]])
    if result [0] == 1:
        st.success("student can be placed.")
    else :
        st.error("student can not be placed.")
