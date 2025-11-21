import streamlit as st
import pandas as pd
from temperature_data import get_latest_readings

def main():
    # st.title("AquaDreams Dashboard")
    items = get_latest_readings('10000000a6485bf1', 'temperature', 10)
    df = pd.DataFrame(items)
    st.line_chart(df,x='ts',y='value')
    
if __name__ == "__main__":
    main()
