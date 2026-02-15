import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
import os

st.set_page_config(page_title='Tractor Sales Forecast', layout='wide')

st.title('↗ Tractor Sales Forecast Dashboard')

# These filenames must match exactly what is downloaded
DATA_FILE = 'tractor_sales.csv'
MODEL_FILE = 'tractor_sales_model.joblib'

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)
    df['Month-Year'] = pd.to_datetime(df['Month-Year'], format='%b-%y')
    df.set_index('Month-Year', inplace=True)
    return df

@st.cache_resource
def load_model():
    return joblib.load(MODEL_FILE)

if not os.path.exists(DATA_FILE) or not os.path.exists(MODEL_FILE):
    st.error(f'Missing files! Please ensure {DATA_FILE} and {MODEL_FILE} are in the same folder as app.py.')
else:
    try:
        df1 = load_data()
        model = load_model()
        forecast_steps = 12
        forecast = model.forecast(forecast_steps)
        forecast_index = pd.date_range(start=df1.index[-1] + pd.DateOffset(months=1), periods=forecast_steps, freq='MS')
        forecast_df = pd.DataFrame({'Forecast': forecast}, index=forecast_index)
        st.subheader('Historical Sales vs 2015 Forecast')
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df1.index, y=df1['Number of Tractor Sold'], name='Historical Sales'))
        fig.add_trace(go.Scatter(x=forecast_df.index, y=forecast_df['Forecast'], name='2015 Forecast', line=dict(dash='dash', color='red')))
        fig.update_layout(template='plotly_white', hovermode='x unified')
        st.plotly_chart(fig, use_container_width=True)
        st.subheader('Forecasted Values (2015)')
        st.dataframe(forecast_df.style.format('{:.2f}'))
    except Exception as e:
        st.error(f'An error occurred: {e}')
