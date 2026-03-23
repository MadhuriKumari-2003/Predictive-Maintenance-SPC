# -------------------------------
# IMPORT LIBRARIES
# -------------------------------
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# STEP 1: GENERATE SENSOR DATA
# -------------------------------
np.random.seed(42)

# Normal operation
temperature = np.random.normal(65, 2, 100)
vibration = np.random.normal(3, 0.5, 100)

# Inject fault (last 15 points abnormal)
temperature[85:] += 10
vibration[85:] += 2

data = pd.DataFrame({
    'Temperature': temperature,
    'Vibration': vibration
})

# -------------------------------
# STEP 2: CALCULATE CONTROL LIMITS
# -------------------------------
mean_temp = data['Temperature'].mean()
std_temp = data['Temperature'].std()

UCL = mean_temp + 3 * std_temp
LCL = mean_temp - 3 * std_temp

# -------------------------------
# STEP 3: DETECT OUT OF CONTROL
# -------------------------------
data['Out_of_Control'] = (
    (data['Temperature'] > UCL) |
    (data['Temperature'] < LCL)
)

# -------------------------------
# STEP 4: CALCULATE Cpk
# -------------------------------
USL = 70
LSL = 60

Cpk = min((USL - mean_temp)/(3*std_temp),
          (mean_temp - LSL)/(3*std_temp))

# -------------------------------
# STEP 5: DISPLAY RESULTS
# -------------------------------
print("First 10 Rows:\n", data.head(10))
print("\nUCL:", round(UCL,2), " LCL:", round(LCL,2))
print("Cpk:", round(Cpk,2))

outliers = data[data['Out_of_Control'] == True]
print("\nOut of Control Points:\n", outliers)

# -------------------------------
# STEP 6: CONTROL CHART
# -------------------------------
plt.figure()
plt.plot(data['Temperature'])
plt.axhline(UCL, linestyle='--')
plt.axhline(LCL, linestyle='--')
plt.title("SPC Control Chart - Temperature")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.show()

# -------------------------------
# STEP 7: RCA LOGIC (SIMPLE)
# -------------------------------
for i in outliers.index:
    if data.loc[i, 'Vibration'] > 4:
        print(f"Time {i}: Possible Root Cause → Bearing Issue (High Vibration)")
    else:
        print(f"Time {i}: Possible Root Cause → Temperature Drift")