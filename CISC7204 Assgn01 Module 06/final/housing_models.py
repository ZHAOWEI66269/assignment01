"""Compare two Ridge models for the Assignment 01 housing dataset."""

import argparse

import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures

DATA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/"
    "data/kc_house_data_NaN.csv"
)
FEATURES = [
    "floors", "waterfront", "lat", "bedrooms", "sqft_basement", "view",
    "bathrooms", "sqft_living15", "sqft_above", "grade", "sqft_living",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", default=DATA_URL)
    dataset = pd.read_csv(parser.parse_args().data)
    dataset = dataset.dropna(subset=["price"])
    features = dataset[FEATURES].copy()
    for column in ["bedrooms", "bathrooms"]:
        features[column] = features[column].fillna(features[column].mean())
    x_train, x_test, y_train, y_test = train_test_split(
        features, dataset["price"], test_size=0.15, random_state=1,
    )
    models = {
        "Linear Ridge": Ridge(alpha=0.1),
        "Quadratic Ridge": make_pipeline(
            PolynomialFeatures(degree=2, include_bias=False), Ridge(alpha=0.1),
        ),
    }
    for name, model in models.items():
        model.fit(x_train, y_train)
        print(f"{name} held-out R²: {model.score(x_test, y_test):.6f}")


if __name__ == "__main__":
    main()
