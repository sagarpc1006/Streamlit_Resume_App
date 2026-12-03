import streamlit as st 
import pandas as pd 

st.sidebar.title('Go To :')
sidebar=st.sidebar.radio('',['About','Skills','Education','Experience','Contact Details'])


if sidebar == 'About':
    st.title('Hi there 👋, I am Sagar Yadav')
    st.title('From Pune')

elif sidebar == 'Skills':
    st.title('My Skills : ')
    st.header('1] Programming Language : ')
    st.subheader('Python, SQL and Java')
