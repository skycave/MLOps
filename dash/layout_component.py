
from dash import dcc, dash_table

import pandas as pd
import numpy as np

def generate_table(dataframe, max_rows=100):
    return dash_table.DataTable(
        id='table',
        columns=[{"name": i, "id": i} for i in dataframe.columns],
        data=dataframe[:max_rows].to_dict('records'),
        page_action='none',
        fixed_rows={'headers': True},
        style_table={'height': '300px', 'overflowY': 'auto'}
        #, 'width':'1000px',},
    )
    
def dropdown_menu(idname, menu, comment, size):
    return dcc.Dropdown(id=idname, 
                        options=[{"label": name, "value": name} for name in menu], 
                        value=menu[1],  
                        placeholder=comment,
                        style={'display':'inline-block','width':size})