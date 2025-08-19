# Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt # type: ignore
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential # type: ignore
from tensorflow.keras.layers import Dense, LSTM # type: ignore

# Load the dataset (replace with actual data)
data = pd.read_csv('demand_data.csv')

# Preprocessing
data['date'] = pd.to_datetime(data['date'])
data['day_of_year'] = data['date'].dt.dayofyear  # Extract day of year for seasonal analysis

# Scaling the data for neural networks
scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(data[['demand']])

# Prepare data for time-series forecasting
def prepare_data(sequence, n_steps):
    X, y = [], []
    for i in range(len(sequence)):
        end_ix = i + n_steps
        if end_ix > len(sequence)-1:
            break
        seq_x, seq_y = sequence[i:end_ix], sequence[end_ix]
        X.append(seq_x)
        y.append(seq_y)
    return np.array(X), np.array(y)

n_steps = 5  # Using past 5 days to predict the next day's demand
X, y = prepare_data(scaled_data, n_steps)

# Reshape for LSTM [samples, timesteps, features]
X = X.reshape((X.shape[0], X.shape[1], 1))

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build the LSTM model
model = Sequential()
model.add(LSTM(50, activation='relu', input_shape=(n_steps, 1)))
model.add(Dense(1))
model.compile(optimizer='adam', loss='mse')

# Train the model
model.fit(X_train, y_train, epochs=50, verbose=1)

# Predict future demand
y_pred = model.predict(X_test)

# Inverse scaling to get actual values
y_pred_inv = scaler.inverse_transform(y_pred)
y_test_inv = scaler.inverse_transform(y_test.reshape(-1, 1))

# Plot actual vs predicted
plt.plot(y_test_inv, label='Actual Demand')
plt.plot(y_pred_inv, label='Predicted Demand')
plt.legend()
plt.show()

# Predict next day's demand
last_days = scaled_data[-n_steps:]  # Last 5 days
last_days = last_days.reshape((1, n_steps, 1))
predicted_demand = model.predict(last_days)
predicted_demand_actual = scaler.inverse_transform(predicted_demand)
print(f"Predicted Demand for Next Day: {predicted_demand_actual[0][0]}")
