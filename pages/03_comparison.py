import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import financial as fin
from datetime import datetime

pages = st.session_state['pages']
mort = st.session_state['mortgage']

fin.display_page_links(pages)

st.header("Loan Comparison")
options = ["Amount Financed","Interest Rate","Years Financed"]
factors = st.multiselect(label="Choose factors to compare:",
               max_selections=2,
               options = options,)
if options[0] in factors and options[1] in factors:
    opt_years = np.arange(5,41,5)
    num_years = st.selectbox(label="Select the number of years.",
                             options=opt_years)
    st.divider()
    cols = st.columns(2)
    with cols[0]:
        initial = st.slider(label="Enter the Initial Amount Financed:",
                value = [100000,500000],
                step = 10000)
    with cols[1]:
        apr = st.number_input(label = "Interest Rate (6.5%):",
                        value = 6.5,format="%0.3f",step=0.025)
    st.divider()
    st.subheader("Payments based on assumptions")
    step = (initial[1]-initial[0])//10
    p0 = np.arange(initial[0],initial[1]+step,step)
    step = 0.05
    rate = np.arange(apr-3*step,apr+3*step+0.001,step)
    matrix = np.zeros((len(p0),len(rate)))
    for i,init in enumerate(p0):
        for j,r in enumerate(rate):
            matrix[i,j] = fin.monthly_payment(r/100,init,num_years*12,0)

    matrix = np.round(matrix,2)
    df = pd.DataFrame(matrix,index = p0,columns = np.round(rate,3))
    color = 'lightgray'
    #st.write(df)
    df = -1*df
    st.write(df.style.applymap(lambda _: f"background-color: {color}",
                      subset = (df.index[4])).format('${:.2f}'))
    #df.style.format('{:.2f}')
    #format_dict = {''}
    
    
elif options[0] in factors and options[2] in factors:
    st.divider()
    cols = st.columns(2)
    with cols[0]:
        initial = st.slider(label="Enter the Initial Amount Financed:",
                value = [100000,500000],
                step = 10000)
    with cols[1]:
        years = st.slider(label = "Years Financed:",
                        value = [5,40],step=5,max_value = 40)
        
elif options[1] in factors and options[2] in factors:
    st.divider()
    cols = st.columns(2)
    with cols[0]:
        apr = st.slider(label = "Interest Rate:",
                        value = [1.0,10.0],step=0.025,format="%0.3f")
    with cols[1]:
        years = st.slider(label = "Years Financed:",
                        value = [5,40],step=5,max_value = 40)
        

    

