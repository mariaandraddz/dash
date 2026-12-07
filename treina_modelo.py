from ucimlrepo import fetch_ucirepo

heart_disease = fetch_ucirepo(id=45)
dados = heart_disease.data.features.copy()
dados["doenca"] = (heart_disease.data.targets["num"] > 0).astype(int)

x = dados.drop(colums='doenca')
y = dados['doenca']

from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=432, stratify=y)

import xgboost as xgb
modelo = xgb.XGBClassifier(objetive='binary:logistic')
modelo.fit(x_train, y_train)
preds = modelo.predict(x_test)

from sklearn.metrics import accuracy_score
acuracia = accuracy_score(y_test, preds)
print(f"A acurácia do modelo é {acuracia:.2%}")
