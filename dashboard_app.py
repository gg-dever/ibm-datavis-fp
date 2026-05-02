import dash
from dash import dcc, html, Input, Output, callback
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import requests
import io

# Load data
URL = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv"
response = requests.get(URL)
csv_content = io.StringIO(response.text)
df = pd.read_csv(csv_content)

# Initialize the Dash app
app = dash.Dash(__name__)

# Define color scheme
colors = {
    'background': '#f8f9fa',
    'text': '#2c3e50',
    'primary': '#3498db',
    'recession': '#e74c3c',
    'non-recession': '#27ae60'
}

# App layout
app.layout = html.Div([
    html.Div([
        html.H1('Automobile Sales Analysis Dashboard', style={'textAlign': 'center', 'marginBottom': 30, 'color': colors['text']}),
        html.P('Analyzing automobile sales trends during recession and non-recession periods',
               style={'textAlign': 'center', 'color': '#7f8c8d', 'marginBottom': 20})
    ], style={'padding': '20px', 'backgroundColor': colors['background']}),

    dcc.Tabs(id='tabs', value='tab-1', children=[
        # Tab 1: Sales Trends
        dcc.Tab(label='Sales Trends Over Time', value='tab-1', children=[
            html.Div([
                dcc.Graph(id='sales-trend-chart'),
                html.Div([
                    html.Label('Filter by Recession:', style={'fontWeight': 'bold'}),
                    dcc.Dropdown(
                        id='recession-filter',
                        options=[
                            {'label': 'All Years', 'value': 'all'},
                            {'label': 'Recession Only', 'value': 1},
                            {'label': 'Non-Recession Only', 'value': 0}
                        ],
                        value='all',
                        style={'width': '100%'}
                    )
                ], style={'width': '20%', 'display': 'inline-block', 'marginRight': '20px'})
            ], style={'padding': '20px'})
        ]),

        # Tab 2: Advertising vs Sales
        dcc.Tab(label='Advertising & Sales Correlation', value='tab-2', children=[
            html.Div([
                dcc.Graph(id='advertising-sales-chart')
            ], style={'padding': '20px'})
        ]),

        # Tab 3: Recession Impact
        dcc.Tab(label='Recession Impact by Vehicle Type', value='tab-3', children=[
            html.Div([
                dcc.Graph(id='vehicle-type-recession-chart'),
                html.Div([
                    html.Label('Select Vehicle Types:', style={'fontWeight': 'bold'}),
                    dcc.Dropdown(
                        id='vehicle-type-filter',
                        options=[{'label': vtype, 'value': vtype} for vtype in df['Vehicle_Type'].unique()],
                        value=df['Vehicle_Type'].unique().tolist(),
                        multi=True,
                        style={'width': '100%'}
                    )
                ], style={'width': '40%', 'display': 'inline-block', 'marginRight': '20px'})
            ], style={'padding': '20px'})
        ]),

        # Tab 4: GDP Analysis
        dcc.Tab(label='GDP During Recession Periods', value='tab-4', children=[
            html.Div([
                dcc.Graph(id='gdp-chart')
            ], style={'padding': '20px'})
        ]),

        # Tab 5: Seasonality
        dcc.Tab(label='Seasonality Impact', value='tab-5', children=[
            html.Div([
                dcc.Graph(id='seasonality-chart')
            ], style={'padding': '20px'})
        ]),

        # Tab 6: Consumer Confidence
        dcc.Tab(label='Consumer Confidence & Price Impact', value='tab-6', children=[
            html.Div([
                html.Div([
                    html.Div([
                        html.H3('Consumer Confidence vs Sales', style={'textAlign': 'center'}),
                        dcc.Graph(id='consumer-confidence-chart')
                    ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '2%'}),
                    html.Div([
                        html.H3('Price vs Sales', style={'textAlign': 'center'}),
                        dcc.Graph(id='price-sales-chart')
                    ], style={'width': '48%', 'display': 'inline-block'})
                ], style={'display': 'flex', 'gap': '20px'})
            ], style={'padding': '20px'})
        ]),

        # Tab 7: Advertising Expenditure
        dcc.Tab(label='Advertising Expenditure Analysis', value='tab-7', children=[
            html.Div([
                html.Div([
                    html.Div([
                        html.H3('Recession vs Non-Recession', style={'textAlign': 'center'}),
                        dcc.Graph(id='advertising-pie-chart')
                    ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '2%'}),
                    html.Div([
                        html.H3('By Vehicle Type (Recession)', style={'textAlign': 'center'}),
                        dcc.Graph(id='vehicle-advertising-pie-chart')
                    ], style={'width': '48%', 'display': 'inline-block'})
                ], style={'display': 'flex', 'gap': '20px'})
            ], style={'padding': '20px'})
        ]),

        # Tab 8: Summary Statistics
        dcc.Tab(label='Key Metrics', value='tab-8', children=[
            html.Div([
                html.Div(id='summary-stats')
            ], style={'padding': '20px'})
        ]),
    ]),

], style={'fontFamily': 'Arial, sans-serif', 'backgroundColor': colors['background'], 'minHeight': '100vh'})

# Callbacks for interactivity

@callback(
    Output('sales-trend-chart', 'figure'),
    Input('recession-filter', 'value')
)
def update_sales_trend(selected_recession):
    if selected_recession == 'all':
        df_filtered = df
    else:
        df_filtered = df[df['Recession'] == selected_recession]

    df_grouped = df_filtered.groupby('Year')['Automobile_Sales'].mean().reset_index()

    fig = px.line(df_grouped, x='Year', y='Automobile_Sales',
                  title='Average Automobile Sales Over Time',
                  markers=True, line_shape='linear')

    fig.update_layout(
        xaxis_title='Year',
        yaxis_title='Average Automobile Sales',
        hovermode='x unified',
        template='plotly_white',
        height=500
    )

    return fig

@callback(
    Output('advertising-sales-chart', 'figure'),
    Input('tabs', 'value')
)
def update_advertising_sales(_):
    df_non_rec = df[df['Recession'] == 0]
    df_trends = df_non_rec.groupby('Year', as_index=False).agg(
        Avg_Sales=('Automobile_Sales', 'mean'),
        Avg_Ad_Spend=('Advertising_Expenditure', 'mean')
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df_trends['Year'],
        y=df_trends['Avg_Sales'],
        mode='lines+markers',
        name='Average Sales',
        line=dict(color='green', width=3),
        marker=dict(size=8)
    ))

    fig.add_trace(go.Scatter(
        x=df_trends['Year'],
        y=df_trends['Avg_Ad_Spend'],
        mode='lines+markers',
        name='Average Ad Spend',
        line=dict(color='blue', width=3, dash='dash'),
        marker=dict(size=8, symbol='square'),
        yaxis='y2'
    ))

    fig.update_layout(
        title='Advertising Expenditure vs Sales (Non-Recession Periods)',
        xaxis_title='Year',
        yaxis_title='Automobile Sales',
        yaxis2=dict(title='Advertising Expenditure', overlaying='y', side='right'),
        hovermode='x unified',
        template='plotly_white',
        height=500,
        legend=dict(x=0.01, y=0.99)
    )

    return fig

@callback(
    Output('vehicle-type-recession-chart', 'figure'),
    Input('vehicle-type-filter', 'value')
)
def update_vehicle_type_recession(selected_vehicles):
    if not selected_vehicles:
        selected_vehicles = df['Vehicle_Type'].unique().tolist()

    grouped_df = df.groupby(['Recession', 'Vehicle_Type'])['Automobile_Sales'].mean().reset_index()
    grouped_df = grouped_df[grouped_df['Vehicle_Type'].isin(selected_vehicles)]

    fig = px.bar(grouped_df, x='Recession', y='Automobile_Sales',
                 color='Vehicle_Type', barmode='group',
                 title='Vehicle-Wise Sales: Recession vs Non-Recession',
                 labels={'Recession': 'Period', 'Automobile_Sales': 'Average Sales'})

    fig.update_xaxes(tickvals=[0, 1], ticktext=['Non-Recession', 'Recession'])

    fig.update_layout(
        hovermode='x unified',
        template='plotly_white',
        height=500
    )

    return fig

@callback(
    Output('gdp-chart', 'figure'),
    Input('tabs', 'value')
)
def update_gdp_chart(_):
    rec_data = df[df['Recession'] == 1].groupby('Year')['GDP'].mean()
    non_rec_data = df[df['Recession'] == 0].groupby('Year')['GDP'].mean()

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=rec_data.index, y=rec_data.values,
        mode='lines+markers',
        name='Recession Period',
        line=dict(color='red', width=2),
        marker=dict(size=6)
    ))

    fig.add_trace(go.Scatter(
        x=non_rec_data.index, y=non_rec_data.values,
        mode='lines+markers',
        name='Non-Recession Period',
        line=dict(color='green', width=2),
        marker=dict(size=6)
    ))

    fig.update_layout(
        title='GDP Variations: Recession vs Non-Recession',
        xaxis_title='Year',
        yaxis_title='Average GDP',
        hovermode='x unified',
        template='plotly_white',
        height=500
    )

    return fig

@callback(
    Output('seasonality-chart', 'figure'),
    Input('tabs', 'value')
)
def update_seasonality_chart(_):
    non_rec_data = df[df['Recession'] == 0]

    fig = px.scatter(non_rec_data, x='Month', y='Automobile_Sales',
                     size='Seasonality_Weight',
                     title='Seasonality Impact on Automobile Sales (Non-Recession)',
                     hover_data=['Year', 'Seasonality_Weight'])

    fig.update_layout(
        xaxis_title='Month',
        yaxis_title='Automobile Sales',
        template='plotly_white',
        height=500
    )

    return fig

@callback(
    Output('consumer-confidence-chart', 'figure'),
    Input('tabs', 'value')
)
def update_consumer_confidence_chart(_):
    rec_data = df[df['Recession'] == 1]

    fig = px.scatter(rec_data, x='Consumer_Confidence', y='Automobile_Sales',
                     title='Consumer Confidence vs Sales (Recession)',
                     trendline='ols')

    fig.update_layout(
        xaxis_title='Consumer Confidence',
        yaxis_title='Automobile Sales',
        template='plotly_white',
        height=400
    )

    return fig

@callback(
    Output('price-sales-chart', 'figure'),
    Input('tabs', 'value')
)
def update_price_sales_chart(_):
    rec_data = df[df['Recession'] == 1]

    fig = px.scatter(rec_data, x='Price', y='Automobile_Sales',
                     title='Vehicle Price vs Sales (Recession)',
                     trendline='ols')

    fig.update_layout(
        xaxis_title='Price',
        yaxis_title='Automobile Sales',
        template='plotly_white',
        height=400
    )

    return fig

@callback(
    Output('advertising-pie-chart', 'figure'),
    Input('tabs', 'value')
)
def update_advertising_pie(_):
    rec_data = df[df['Recession'] == 1]
    non_rec_data = df[df['Recession'] == 0]

    rec_total = rec_data['Advertising_Expenditure'].sum()
    non_rec_total = non_rec_data['Advertising_Expenditure'].sum()

    fig = go.Figure(data=[go.Pie(
        labels=['Recession', 'Non-Recession'],
        values=[rec_total, non_rec_total],
        hole=0.3
    )])

    fig.update_layout(
        title='Advertising Expenditure Distribution',
        height=400
    )

    return fig

@callback(
    Output('vehicle-advertising-pie-chart', 'figure'),
    Input('tabs', 'value')
)
def update_vehicle_advertising_pie(_):
    rec_data = df[df['Recession'] == 1]
    vehicle_ad = rec_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum()

    fig = go.Figure(data=[go.Pie(
        labels=vehicle_ad.index,
        values=vehicle_ad.values,
        hole=0.3
    )])

    fig.update_layout(
        title='Ad Spend by Vehicle Type (Recession)',
        height=400
    )

    return fig

@callback(
    Output('summary-stats', 'children'),
    Input('tabs', 'value')
)
def update_summary_stats(_):
    total_sales = df['Automobile_Sales'].sum()
    avg_sales = df['Automobile_Sales'].mean()
    rec_sales = df[df['Recession'] == 1]['Automobile_Sales'].mean()
    non_rec_sales = df[df['Recession'] == 0]['Automobile_Sales'].mean()

    decline = ((non_rec_sales - rec_sales) / non_rec_sales) * 100

    stats = [
        html.Div([
            html.Div([
                html.H4('Total Sales', style={'color': colors['primary']}),
                html.H2(f"{total_sales:,.0f}", style={'color': colors['text']})
            ], style={'width': '23%', 'display': 'inline-block', 'marginRight': '2%', 'padding': '20px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),

            html.Div([
                html.H4('Average Sales', style={'color': colors['primary']}),
                html.H2(f"{avg_sales:,.0f}", style={'color': colors['text']})
            ], style={'width': '23%', 'display': 'inline-block', 'marginRight': '2%', 'padding': '20px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),

            html.Div([
                html.H4('Recession Sales', style={'color': colors['recession']}),
                html.H2(f"{rec_sales:,.0f}", style={'color': colors['text']})
            ], style={'width': '23%', 'display': 'inline-block', 'marginRight': '2%', 'padding': '20px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),

            html.Div([
                html.H4('Non-Recession Sales', style={'color': colors['non-recession']}),
                html.H2(f"{non_rec_sales:,.0f}", style={'color': colors['text']})
            ], style={'width': '23%', 'display': 'inline-block', 'padding': '20px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
        ], style={'marginBottom': '20px'}),

        html.Div([
            html.Div([
                html.H4('Sales Decline During Recession', style={'color': colors['recession']}),
                html.H2(f"{decline:.1f}%", style={'color': colors['text']})
            ], style={'width': '30%', 'display': 'inline-block', 'padding': '20px', 'backgroundColor': 'white', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'})
        ], style={'marginBottom': '20px'}),
    ]

    return stats

# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=8050)
