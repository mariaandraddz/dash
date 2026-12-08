from ucimlrepo import fetch_ucirepo
from dash import Dash, dcc, html
import plotly.express as px

heart_disease = fetch_ucirepo(id=45)

dados = heart_disease.data.features.copy()
dados["doenca"] = (heart_disease.data.targets["num"] > 0).astype(int)


figura_boxplot = px.box(dados, x="doenca", y="age", color="doenca", title="Boxplot de Idades")

figura_histograma = px.histogram(
    dados,
    x='age',
    nbins=20,
    title='Distribuição de Idade dos Pacientes com Doença Cardíaca'
)

figura_boxplot = px.box(
    dados,
    x='doenca',
    y='age',
    title='Boxplot de Idades'
)

app = Dash(__name__)
app.layout = html.Div([
    html.H1("Análise de dados do UCI Repository Heart Disease Dataset"),
    html.Div([
        html.H2('Histograma de Idade'),
        dcc.Graph(figure=figura_histograma),
        ]),
    html.Div([
        html.H2('Boxplot de Idades'),
        dcc.Graph(figure=figura_boxplot)
        ])
])


if __name__ == '__main__':
    app.run(debug=True)