from dash import Dash, dcc, html
from dash.dependencies import Input, Output, State

app= Dash(__name__)
app.layout = html.Div([
    # input da idade
    html.Label("Idade"),
    dcc.Input(id="input", type="number", value=0),

    # botão de submeter
    html.Button('Entrar', id='btnSubmeter'),

    #output de meses
    html.Div(id= "output-meses")
])

@app.callback(
    output= Output("output-meses", "children"),
    input = Input("idade", "value"),
    state = State("idade", "value"),
    prevent_initial_call=True
)


def calcula_meses(n_clicks, idade):
    if n_clicks == 0 or idade is None:
        return ""
    return idade + 12


app.run(debug=True)