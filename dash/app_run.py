from dash import Dash
from dash.dependencies import Input, Output

import plotly.express as px
import plotly.graph_objects as go

import app_layout as al
import mylib as my

import pandas as pd
import numpy as np
import sys, os


DB_NAME = "postgres"
table_name = "steel"
DB_HOST = "172.18.0.2" 

df = my.db_to_df(DB_HOST=DB_HOST,
                DB_NAME=DB_NAME,
                table_name=table_name)

app = Dash()
app.layout = al.app_layout(df)

@app.callback(
    Output(component_id='graph1', component_property='figure'),
    Input(component_id='name1', component_property='value'),
    Input(component_id='name2', component_property='value'),
)
def graph(xvar, yvar):
    fig = px.scatter(df, x=xvar, y=yvar, width=400, height=300)
#     fig.update_layout(title_text='scatter plot of '+xvar+" vs. "+yvar, title_font_size=10)
    return fig


@app.callback(
    Output(component_id='text1', component_property='children'),
    Input(component_id='name5', component_property='value')
)
def text(var):
    return df[var].tolist()[-1]



@app.callback(
    Output(component_id='graph2', component_property='figure'),
    Input(component_id='name3', component_property='value'),
    Input(component_id='name4', component_property='value'),
)
def graph(xvar, yvar):
    fig = px.scatter(df, x=xvar, y=yvar, width=400, height=300)
#     fig.update_layout(title_text='scatter plot of '+yvar+" vs. "+xvar, title_font_size=10)
    return fig






@app.callback(
    Output(component_id='graph3', component_property='figure'),
    Input(component_id='name5', component_property='value')
)
def graph(var):
    fig = px.line(df, y=var, width=700, height=400)
    return fig




@app.callback(
    Output(component_id='graph4', component_property='figure'),
    Input(component_id='name6', component_property='value'),
    Input(component_id='name7', component_property='value'),
    Input(component_id='name8', component_property='value'),
)
def graph(xvar, yvar, group):
    dt = df.groupby([xvar, group]).count()[yvar].reset_index()
    fig = px.bar(dt, x=xvar, y=yvar, color=group, barmode="group")    
    return fig


@app.callback(
    Output(component_id='graph5', component_property='figure'),
    Input(component_id='name9', component_property='value'),
    Input(component_id='name10', component_property='value'),
)
def graph(group, yvar):
    dt = df.groupby([group]).count()[yvar].reset_index()
    fig = px.pie(dt, values=yvar, names=group)
    return fig



if __name__ == '__main__': 
    app.run(host="0.0.0.0", port=8050)
    
    