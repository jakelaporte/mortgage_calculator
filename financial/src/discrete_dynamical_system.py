from math import log
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from collections.abc import Iterable

def bisection(f,a,b,tol=1E-4):
    """
    bisection - returns the root of a function
    Input:
        f - function that can be evaluated at a and b
        a - left interval in consideration
        b - right interval in consideration
        tol - tolerance at which the algorithm should stop
    Output:
        return a root of the function between a and b
    """
    if f(a)*f(b)>0:
        return ("Interval problem")
    ans = (a+b)/2
    while abs(f(ans))>tol:
        if f(a)*f(ans)>=0:
            a = ans
        else:
            b = ans
        ans = (a+b)/2
    return ans

def monthly_payment(r,p0,n,pn=0): 
    """
    d(r,p0,n,pn=0) - monthly payment for an initial value of p0, an APR of r, 
                    and n payments to get to pn final
    Input:
        r - Annual percentage rate
        p0 - initial value of loan or investment
        n - number of payments before reaching pn
        pn - the final value which is generally 0
    """
    return r/12*((pn-p0*(1+r/12)**n)/((1+r/12)**n-1))

def final_value(r,p0,n,d):
    """
    pn(r,p0,n,d) - final value after n payments of d,an APR of r, and initial value of p0
        r - Annual percentage rate
        p0 - initial value of loan or investment
        n - number of payments before reaching pn
        d - monthly payment
    """
    return (1+r/12)**n*(p0+(12*d)/r)-(12*d)/r

def apr(p0,n,d,pn=0):
    """
    r(p0,n,d,pN=0) - annual interest rate needed for the 
        p0 initial value, n payments, d monthly payment, and pn final value
        to work out. Note that it may be possible to over constrain the problem
        which give no answer.

    Input: 
        p0 - initial value of loan or investment
        n - number of payments before reaching pn
        d - monthly payment
        pn - the final value which is generally 0
    """
    f = lambda r: pn-final_value(r,p0,n,d)
    if f(0.00001)*f(0.999999)>0:
        return ("no answer")
    r = bisection(f,0.00001,0.999999)
    return(r) 

def initial_balance (r,n,d,pn=0):
    """
    p0 (r,n,d,pn) - Initial balance if n payments of d are made with an APR of r
                    to get to pn final value.
    Input: 
        n - number of payments before reaching pn
        d - monthly payment
        pn - the final value which is generally 0
        r - Annual percentage rate
    """
    return (pn+12*d/r)/(1+r/12)**n-12*d/r

def num_payments (p0,r,d,pn=0): 
    """
    n (p0,r,d,pn=0) - the number of d payments to go from p0 to pn with an APR of r

    Input: 
        p0 - initial value of loan or investment
        d - monthly payment
        pn - the final value which is generally 0
        r - Annual percentage rate
    """
    return(log((r*pn+12*d)/(r*p0+12*d))/log(1+r/12))

def dds(p0,r,d,n,start_date = datetime.today()):
    """
    dds - returns a dataframe with n payments of $d dollars on an initial
          amount of $p0 and an annual interest rate of r.

          this assumes that the dds proceeds on the same payment scale.
    """


    df = pd.DataFrame()
    df1 = pd.DataFrame()
    begin_balance = [p0]
    principal = [0]
    payment = [0]
    end_balance=[p0]
    interest = [0]
    rate = r/12
    start_date = start_date.replace(day=1).date()
    time = [start_date]

    if isinstance(d, Iterable):
        for i in range(1,n+1):
            next_month = (time[-1]+timedelta(days=31)).replace(day=1)
            time.append(next_month)
            payment.append(d[i])
            begin_balance.append(end_balance[i-1])
            interest.append(rate*begin_balance[i])
            principal.append(payment[i]-interest[i])
            end_balance.append(begin_balance[i]-payment[i]+interest[i])
            if end_balance[-1] < 0:
                payment[-1] = begin_balance[-1]+interest[-1]
                principal[-1]=(begin_balance[-1])
                end_balance[-1]=(begin_balance[-1]-payment[-1]+interest[-1])
                break
    else:
        for i in range(1,n+1):
            next_month = (time[-1]+timedelta(days=31)).replace(day=1)
            time.append(next_month)
            payment.append(d)
            begin_balance.append(end_balance[i-1])
            interest.append(rate*begin_balance[i])
            principal.append(payment[i]-interest[i])
            end_balance.append(begin_balance[i]-payment[i]+interest[i])

    df['date']=time.copy()
    df1['date']=time.copy()
    df['begin_balance']=begin_balance
    df1['begin_balance']=begin_balance.copy()
    df['begin_balance']=df['begin_balance'].map(lambda x: f"${x:,.2f}")
    df['payment']=payment
    df1['payment']=payment
    df['payment']=df['payment'].map(lambda x: f"${x:,.2f}")
    df['principal']=principal
    df1['principal']=principal
    df['principal']=df['principal'].map(lambda x: f"${x:,.2f}")
    df['interest']=interest
    df1['interest']=interest
    df['interest']=df['interest'].map(lambda x: f"${x:,.2f}")
    df['end_balance']=end_balance
    df1['end_balance']=end_balance
    df['end_balance'] = df['end_balance'].map(lambda x: f"${x:,.2f}")
    return df,df1

