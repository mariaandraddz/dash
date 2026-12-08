from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from ucimlrepo import fetch_ucirepo
import xgboost as xgb

heart_disease = fetch_ucirepo(id=45)
dados = heart_disease.data.features.copy()
dados["doenca"] = (heart_disease.data.targets["num"] > 0).astype(int)

x = dados.drop(columns="doenca")
y = dados["doenca"]

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=432, stratify=y
)

modelo = xgb.XGBClassifier(objective="binary:logistic", eval_metric="logloss")
modelo.fit(x_train, y_train)
preds = modelo.predict(x_test)

acuracia = accuracy_score(y_test, preds)
print(f"A acurácia do modelo é {acuracia:.2%}")