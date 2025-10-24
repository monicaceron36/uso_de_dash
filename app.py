import plotly.express as px
from dash import Dash, dcc, html


app=Dash()   #iniciamos un aplicacio de dash

datos= px.data.tips() #guardamos los datos de potly express
mi_figura= px.pie(datos,names="sex", values="tip")


app.layout=html.Div([
        dcc.Graph(figure= mi_figura)
])


app.run(debug=True, use_reloader=False)