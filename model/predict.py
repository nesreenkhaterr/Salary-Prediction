import joblib
from model.preprocess import preprocess

model = joblib.load("model/model.pkl")

def inference(data: dict):
    X = preprocess(data)
    return float(model.predict(X)[0])