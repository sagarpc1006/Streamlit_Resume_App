import streamlit as st 
import pandas as pd 

st.markdown("""
<style>
[data-testid="stSidebar"] h1 {
    font-size: 32px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    font-size: 22px;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title('Go To :')
sidebar = st.sidebar.radio(
    '',
    ['About', 'Skills', 'Education', 'Experience', 'Contact Details']
)

skills ={
    '1] Programming Language : ':'Python, SQL & Java.',
    '2] Database : ':'MySQL, PostgreSQL & MongoDB.',
    '3] Framework : ':'Numpy, Pandas, Matplot, Seaborn,Django, FastAPI & Streamlit.',
    '4] Tools : ':'VSCode, Antigravity, Postman, Power BI, Git & GitHub.',
}
hello={
    '1] Programming Language : ':['World']
}
if sidebar == 'About':
    st.title('Hi there 👋, I am Sagar Yadav')
    st.write('')
    st.title('From Pune')
    st.write('')
    st.subheader('I’m a 2nd-year B.Tech student in Artificial Intelligence & Data Science, passionate about Data Analysis , Machine Learning, and building practical solutions to real-world problems.')
    st.subheader('I enjoy learning by building projects and participating in hackathons, where I get to explore new technologies, work with teams, and turn ideas into working solutions.')


elif sidebar == 'Skills':
    st.title('My Skills : ')
    st.write('')
    st.write('')
    for key,value in skills.items():
        st.subheader(f'{key}{value}')
        st.write('')
        st.write('')


elif sidebar == 'Education':
    st.title('My Education :')
    st.write('')

    st.markdown("""
    <style>
    div[data-testid="stExpander"] summary {
        min-height: 3.5rem;
        padding: 0.8rem;
    }
    div[data-testid="stExpander"] summary p {
        font-size: 25px !important;
    }
    div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] p {
        font-size: 22px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    with st.expander('Bachelor of Technology - Artificial Intelligence and Data Science'):
        st.write('Indira College of Engineering and Management, Pune')
        col1,col2=st.columns(2)
        with col1:
            st.write('Grade - 8.68 CGPA')
        with col2:
            st.write('Ongoing')

    st.write('')
    with st.expander('Higher Secondary Certificate'):
        st.write('Dr. D.Y Patil Junior College')
        col1,col2=st.columns(2)
        with col1:
            st.write('Grade - 77 %')
        with col2:
            st.write('MAR 2025')

    st.write('')
    with st.expander('Secondary School Certificate'):
        st.write('Dr. D.Y Patil English Medium School')
        col1,col2=st.columns(2)
        with col1:
            st.write('Grade - 84 %')
        with col2:
            st.write('MAR 2023')

elif sidebar=='Experience':
    st.title('My Experience : ')
    st.header('Hackathons : ')
    st.markdown("""
            <style>
            div[data-testid="stExpander"] summary {
                min-height: 3.5rem;
                padding: 0.8rem;
            }
        
            div[data-testid="stExpander"] summary p {
                font-size: 25px !important;
            }
        
            div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] p {
                font-size: 22px !important;
            }
            </style>
            """, unsafe_allow_html=True)
    
    with st.expander('Hackoverflow 4.0 : '):
        col1,col2=st.columns(2)
        with col1:
            st.write('Skills : Django, GitHub & sqlite')
        with col2:
            st.write('MAR 2026')
    st.write('')
    with st.expander('Varithon : '):
        col1,col2=st.columns(2)
        with col1:
            st.write('Skills : Django, React & MySQL')
        with col2:
            st.write('AUG 2026')
    st.write('')
    with st.expander('Kurukshetra : '):
        col1,col2=st.columns(2)
        with col1:
            st.write('Skills : FastAPI, React & PostgreSQL')
        with col2:
            st.write('SEP 2026')

elif sidebar == 'Contact Details':
    st.title('Get In Touch')

    st.markdown("""
    <style>
    div[data-testid="stExpander"] summary {
        min-height: 3.5rem;
        padding: 0.8rem;
    }

    div[data-testid="stExpander"] summary p {
        font-size: 25px !important;
    }

    div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] p {
        font-size: 22px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    with st.expander('Linkedin : '):
        st.write('https://www.linkedin.com/in/sagar-yadav-3b4381384/')
    with st.expander('GitHub : '):
        st.write('https://github.com/sagarpc1006')
    with st.expander('Email : '):
        st.write('sagarpc1006@gmail.com')
    