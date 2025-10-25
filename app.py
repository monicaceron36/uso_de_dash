import plotly.express as px
from dash import Dash, dcc, html


app=Dash()   #iniciamos un aplicacio de dash

datos= px.data.tips() #guardamos los datos de potly express
mi_figura= px.pie(datos,names="sex", values="tip")

datos_1= px.data.gapminder()

datos_2007 = datos_1[datos_1["year"] == 2007]

datos_promedio = datos_2007.groupby("continent", as_index=False)["lifeExp"].mean()

grafico_barra = px.bar(datos_promedio, x="continent", y="lifeExp" )
    

app.layout=html.Div([
        html.H1("grafico de torta  con Dash y Plotly"),
        dcc.Graph(figure=mi_figura), 
        html.H1("poblacion por continente año 2007"),
        dcc.Graph(figure=grafico_barra) 

])
if __name__ == "__main__":
        app.run(debug=True, use_reloader=False)