import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

def change_attribute(key1,key2):
    """
    changes the session_state[key1] attribute to the 
        session_state[key2] value where key1 is usually 
        a variable used in the program and key2 is a form
        key.
    """
    val = st.session_state[key2]
    st.session_state[key1]=val

def display_page_links(pages):
    """
    pages - a dictionary with page labels as keys and page names as
            values.
    """
    for key in pages.keys():
        st.sidebar.page_link(pages[key],label=key)
    return None

def session():
    for key in st.session_state.keys():
        st.write(key, st.session_state[key])
    return None