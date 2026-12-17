import pandas as pd
import joblib

encoder = joblib.load("model/onehot_encoder.pkl")
scaler = joblib.load("model/scaler.pkl")
meta = joblib.load("model/meta.pkl")

def preprocess(data: dict):
    df = pd.DataFrame([data])                          

    if df.loc[0, "Job Title"] not in meta["job_titles"]:
        df["Job Title"] = "Others"

    enc = pd.DataFrame(
        encoder.transform(df[meta["onehot_features"]]),
        columns=encoder.get_feature_names_out(meta["onehot_features"]),
        index=df.index,
    )
    df = pd.concat([df.drop(columns=meta["onehot_features"]), enc], axis=1)

    df[meta["num_features"]] = scaler.transform(df[meta["num_features"]])

    return df[meta["columns"]]