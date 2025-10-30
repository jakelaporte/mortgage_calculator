import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import financial as fin
from datetime import datetime

pages = st.session_state['pages']
mort = st.session_state['mortgage']
payment = st.session_state['payment']
add_monthly = st.session_state['monthly']
fin.display_page_links(pages)
st.header("Payoff Scenario")

if mort is not None:
    monthly_payments = mort.data['payment'].copy()

    st.sidebar.divider()
    restart_payoff = st.sidebar.button("Restart")

    add_payment = st.sidebar.form("Add Payment")
    dt = add_payment.date_input("Date",format="YYYY-MM-DD")
    amt = add_payment.number_input("Amount",min_value=0)
    btn_add = add_payment.form_submit_button("Add")
    monthly = st.sidebar.number_input("Monthly Principal Payment:",
                                          min_value = 0,
                                          value = add_monthly,
                                          )
    

    if monthly>0:
        monthly_payments+= monthly
        st.session_state['monthly']=monthly

    if restart_payoff:
        mort = st.session_state['mortgage']
        st.session_state['payment'] = {}
        monthly_payments = mort.data['payment'].copy()
        payment = {}

    if btn_add:
        payment[dt.strftime("%Y-%m")]=amt
        st.session_state['payment'] = payment
        

    if len(payment)>0:
        for key in payment.keys():
            dt = datetime.strptime(key,'%Y-%m').date()
            monthly_payments[dt]+=payment[key]
    
    
    temp = mort.change_payment(monthly_payments.values,mort.start_date.strftime("%Y-%m"))
    yearly_table,payment_,principal,interest = mort.analyze_mortgage(temp)
    body = ""
    body += "| Summary | Value | \n"
    body += "|---|---| \n"
    body += f"|:blue-background[Total Principal:] | \${principal:,.2f}| \n  "
    body += f"|:blue-background[Total Interest:] | \${interest:,.2f}| \n "
    body += f"|:blue-background[Total Payments:] | \${payment_:,.2f}| \n "
    st.markdown(body)
    st.table(yearly_table.loc[:,["principal","interest","payment"]])
    payments = pd.Series(payment)
    payments = payments.rename('payments')
    payments = pd.DataFrame(payments).sort_index() 
    payments['delete'] = [False]*len(payments)
    payments = st.data_editor(payments)
    del_idx=list(payments[payments["delete"]==True].index)
    payments = payments.drop(del_idx)
    if len(del_idx)>0:
        for idx in del_idx:
            st.session_state['payment'].pop(idx)

    st.subheader("Amortization Table")
    st.write(temp)




