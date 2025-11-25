import yfinance as yf
from prophet import Prophet
import pandas as pd
import plotly.graph_objects as go

# Step 1: Download historical data
ticker = "AAPL"
data = yf.download(ticker, period="3y", interval="1d")
df = data[['Close']].reset_index()
df.columns = ['ds', 'y']

# Step 2: Fit Prophet model
model = Prophet(daily_seasonality=True)
model.fit(df)

# Step 3: Make 30-day forecast
future = model.make_future_dataframe(periods=100)
forecast = model.predict(future)

# Step 4: Create interactive plot
fig = go.Figure()

# Forecasted price
fig.add_trace(go.Scatter(
    x=forecast['ds'],
    y=forecast['yhat'],
    mode='lines',
    name='Forecast',
    line=dict(color='blue')
))

# Upper bound
fig.add_trace(go.Scatter(
    x=forecast['ds'],
    y=forecast['yhat_upper'],
    fill=None,
    mode='lines',
    name='Upper Bound',
    line=dict(color='lightblue'),
))

# Lower bound (fill to upper for shaded area)
fig.add_trace(go.Scatter(
    x=forecast['ds'],
    y=forecast['yhat_lower'],
    fill='tonexty',
    mode='lines',
    name='Lower Bound',
    line=dict(color='lightblue'),
))

# Historical data
fig.add_trace(go.Scatter(
    x=df['ds'],
    y=df['y'],
    mode='markers',
    name='Actual',
    marker=dict(color='black', size=5)
))

# Layout
fig.update_layout(
    title=f"{ticker} 30-Day Forecast (Interactive)",
    xaxis_title='Date',
    yaxis_title='Price',
    hovermode='x unified'
)

fig.show()
