from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

def train_pipeline(df):
    X = df[["degree", "betweenness", "clustering"]]
    y = df["spread"]

    X_train, X_test, y_train, y_test = train_test_split(X, y)

    from src.ml.model import train_model
    model = train_model(X_train, y_train)

    preds = model.predict(X_test)

    mse = mean_squared_error(y_test, preds)

    print("MSE:", mse)

    return model

def print_feature_importance(model):
    importance = model.feature_importances_
    print("Feature Importance:", importance)