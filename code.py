
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import BaggingRegressor, Gradient BoostingRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score from sklearn.preprocessing import RobustScaler
file_path = "/content/car_prediction data updated_random.csv"
data pd.read_csv(file_path)
data= pd.get_dummies(data, drop_first=True)
data['warranty'] = np.random.randint(0, 2, size-data.shape[0]) data['Insurance'] = np.random.randint(0, 2, size=data.shape[0]) data['Demand Score'] = np.random.uniform(0, 1, size-data.shape[0])
x= data.drop(columns=['Selling_Price'])
y= data['Selling Price']
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
scaler Robustscaler()
x_train_scaled
scaler.fit_transform(X_train)
x_test_scaled = scaler.transform(x_test)

xgb_model
-
XGBRegressor(n estimators-100, learning rate-0.1, max depth-3, random state-42, objective='reg:squarederror") xgb_model.fit(x_train_scaled, y_train)
y_pred_xgb = xgb_model.predict(x_test_scaled)
def evaluate model (y true, y pred, model name):
print (f" (model_name) Performance:")
print("R-squared (R2): (r2_score (y_true, y_pred): .2f)")
print("Mean Absolute Error (MAE): (mean absolute error (y true, y pred):.2f}")
print("Mean Squared Frror (MSE): (mean squared_error(y_true, y_pred):.2f}\n")
evaluate_model(y_test, y pred bagging, "Bagging Regressor")
evaluate_model(y_test, y_pred_gb, "Gradient Boosting Regressor")
evaluate_model(y_test, y_pred_xgb, "XGBoost Regressor")
def predict_car_price(input_features):
input_df = pd.DataFrame([input_features])
input_df pd.get_dummies (input_df, drop first-True) input_df - input_df.reindex(columns-x.columns, fill_value-0)
input_scaled = scaler.transform(input df)
predicted price - xgb_model.predict(input_scaled) return predicted price[0]
