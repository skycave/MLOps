
from dash import html, dcc
from dash.dependencies import Output

import pandas as pd
import numpy as np

import layout_component as lc


def app_layout(df):
    colnames = df.columns.tolist()
    num_cols = df.select_dtypes(include=np.number).columns.tolist()
    cat_cols = df.select_dtypes(exclude=np.number).columns.tolist()
    layout = html.Div(children = [
    
    ## side by side scatter plot 1 ##
    html.Div([
        html.H1(children = 'dropdown'),
        html.Div([
            lc.dropdown_menu(idname='name1',
                          menu=colnames,
                          comment="select column", size=200),
            lc.dropdown_menu(idname='name2', 
                          menu=colnames, 
                          comment='select column', size=200),
            dcc.Graph(id='graph1'),   
        ]),
    ], style={'display':'inline-block'}),


    
    
    ## side by side scatter plot 2 ##
    html.Div([    
        html.H1(children = 'side-by-side plot'),
        html.Div(children=[
            lc.dropdown_menu(idname='name3',
                          menu=colnames,
                          comment="select column", size=200),
            lc.dropdown_menu(idname='name4', 
                          menu=colnames, 
                          comment='select column', size=200),
            dcc.Graph(id='graph2'),
        ]),
    ], style={'display':'inline-block'}),   
    
    
    html.Hr(style={'border-width':2}),
    
    ## time series plot ##
    html.Div([
        html.H1('timeseries_graph'),
        html.Output(id='text1'),
        html.Div([
            lc.dropdown_menu(idname='name5',menu=num_cols,comment='select_column',size=200),
            dcc.Graph(id='graph3'),
        ]),
    ], style={'display':'block'}), 

    
    
    
    ## data table ##
    html.Div([
        html.H1('table'),
        lc.generate_table(df)
    ], style={'display':'block'}),         

    
    
    ## grouped bar chart ##
    html.Div([    
        html.H1(children = 'bar chart'),
        html.Div(children=[
            lc.dropdown_menu(idname='name6',
                          menu=cat_cols,
                          comment="select column", size=200),
            lc.dropdown_menu(idname='name7', 
                          menu=num_cols, 
                          comment='select column', size=200),
            lc.dropdown_menu(idname='name8', 
                          menu=cat_cols, 
                          comment='select column', size=200),
            dcc.Graph(id='graph4'),
        ]),
    ], style={'display':'block'}), 
    
 
    
    
    ## pie chart ##
    html.Div([    
        html.H1(children = 'pie chart'),
        html.Div(children=[
            lc.dropdown_menu(idname='name9',
                          menu=cat_cols,
                          comment="select column", size=200),
            lc.dropdown_menu(idname='name10', 
                          menu=num_cols, 
                          comment='select column', size=200),
            dcc.Graph(id='graph5'),
        ]),
    ], style={'display':'block'}),     
    
    ## shap?
    
] 
#                       ,style={'backgroundColor':'lightgray'}
                     )

    return layout



