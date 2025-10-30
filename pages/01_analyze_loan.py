import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import financial as fin

pages = st.session_state['pages']
mort = st.session_state['mortgage']

fin.display_page_links(pages)
st.header("Loan Analysis")
## page results
if mort is not None:
    st.write(mort)
    yearly_table,payment,principal,interest = mort.analyze_mortgage(mort.data)
    body = ""
    body += "| Summary | Value | \n"
    body += "|---|---| \n"
    body += f"|:blue-background[Total Principal:] | \${principal:,.2f}| \n  "
    body += f"|:blue-background[Total Interest:] | \${interest:,.2f}| \n "
    body += f"|:blue-background[Total Payments:] | \${payment:,.2f}| \n "
    st.markdown(body)
    st.table(yearly_table.loc[:,["principal","interest","payment"]])