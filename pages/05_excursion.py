import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import financial as fin

pages = st.session_state['pages']
mort = st.session_state['mortgage']

fin.display_page_links(pages)
st.header("Excursion")

