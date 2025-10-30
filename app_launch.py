import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import financial as fin

### Initial Layout of App #############################
pages = {':house: Home':'app_launch.py',
         'Analyze Loan':'pages/01_analyze_loan.py',
         'Payoff Analysis':"pages/02_payoff_analysis.py",
         'Loan Comparison':"pages/03_comparison.py",
         'What can I Afford':"pages/04_loan_size.py",
         'Excursion' : 'pages/05_excursion.py'
}
if 'mortgage' not in st.session_state:
    st.session_state['mortgage']=None

if 'pages' not in st.session_state:
    st.session_state['pages'] = pages

if 'payment' not in st.session_state:
    st.session_state['payment'] = {}

if 'monthly' not in st.session_state:
    st.session_state['monthly'] = 0

fin.display_page_links(pages)
st.sidebar.divider()
restart_button = st.sidebar.button("Restart",key="main_restart")

if restart_button:
    st.session_state['mortgage']=None
    st.session_state['pages'] = pages
    st.session_state['payment'] = {}




st.header("Financial Calculator")
fin_calc = ['Mortgage', 'Loan Comparison', 'Car']
calc = st.selectbox("Select your calculation.",
                    options = fin_calc,
                    index=0,
                    placeholder="Select the calculation ...")
mort = st.session_state['mortgage']
if calc == 'Mortgage':
    if mort is None:
        with st.form("mortgage_info"):
            st.write("Fill out the information below on the Mortgage.")
            initial = st.number_input(label="Loan Amount:",format="%s",
                                      value = 250000,step = 1000)
            apr = st.number_input("Interest Rate:",format="%0.3f",
                                  value = 6.625)
            num_years = st.slider("Loan Term (Years):",
                                  value = 15,min_value=5,max_value=40)
            start_date = st.date_input("Start Date for Loan",
                                       value = pd.to_datetime('2023/09/01'))
            ok_btn = st.form_submit_button("OK")
        if ok_btn:
            mort = fin.Mortgage(initial,apr/100,num_years*12,start_date)
            st.write(mort)
            st.write(mort.disp)
            st.session_state['mortgage']=mort
            st.rerun()
    else:
        st.write(mort)
        st.write(mort.disp)

if calc == "Loan Comparison":
    st.write("Scenarios")

    
    
        
