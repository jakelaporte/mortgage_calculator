import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import timedelta
from .discrete_dynamical_system import *

class Mortgage(object):
    def __init__(self,initial,apr,num_payments,start_date="2023-09-01"):
        self.dt_format = "%b-%Y"
        self.start_date = pd.to_datetime(start_date)
        self.initial = initial
        self.apr = apr
        self.num_payments = num_payments
        self.num_years = num_payments//12
        self.monthly_payment = -monthly_payment(apr,initial,num_payments,0)
        self.disp, self.data = dds(initial,
                        apr,
                        self.monthly_payment,
                        self.num_payments,
                        self.start_date)
        self.data['year'] = self.data['date'].apply(lambda x: str(x.year))
        self.data = self.data.set_index('date')
        self.disp = self.disp.set_index('date')

    def __repr__(self):
        ans = ""
        ans += f"Initial Loan Amount: ${self.initial:,.2f} \n"
        ans += f"APR: {self.apr*100:0.3f}% \n"
        ans += f"Years Financed:{self.num_years:3d} \n"
        ans += f"Start Date: {self.start_date.strftime(self.dt_format)} -> "
        end_date = self.month_delta(self.start_date,self.num_payments)
        ans += f"End Date: {end_date.strftime(self.dt_format)} \n"
        ans += f"Monthly Payment: ${self.monthly_payment:0.2f}"
        return ans
    
    def month_delta(self,start_date,num_months):
        next_date = start_date
        for i in range(num_months):
            next_date = (next_date+timedelta(days=31)).replace(day=1)
        return next_date
    
    def analyze_mortgage(self,df):
        total_payments = df['payment'].sum()
        total_principal = df['principal'].sum()
        total_interest = df['interest'].sum()
        if 'year' not in df.columns:
            df['year']= df['date'].apply(lambda x: str(x.year))
        yearly_table = df.pivot_table(values = ['payment','principal','interest'],
                                         index=['year'],aggfunc = 'sum')
        return yearly_table, total_payments, total_principal, total_interest
    
    def change_payment(self,new_payment,start_date,end_date=None):
        data = self.data.copy()
        np_start_date = pd.to_datetime(start_date).date()
        if end_date is not None:
            np_end_date = pd.to_datetime(end_date).date()
            data.loc[np_start_date:np_end_date,'payment'] = new_payment
        else:
            data.loc[np_start_date:,'payment'] = new_payment

        _,data = dds(self.initial,self.apr,data['payment'].values,
                        self.num_payments,self.start_date)
 
        return data
        



    

    

