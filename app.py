from ucimlrepo import fetch_ucirepo

heart_disease = fetch_ucirepo(id=45)

dados = heart_disease.data.features
print(dados)

px.histogram(dados, x='age', nbins=20, title='Distribuição de Idade dos Pacientes com Doença Cardíaca')