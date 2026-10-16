#analyze.py
#Risk intelligence analysis of January 2023 US flight data

import pandas as pd 

# Load the data
df = pd.read_csv(
    'data_2023_jan.csv', 
    sep=',',
    header=0,
    low_memory=False

)

# Name the columns 
df.columns = [
    'FlightDate', 'Airline', 'Origin', 'Dest', 'DepDelay', 'ArrDelay', 'Cancelled', 'CancellationCode', 'Diverted', 'Distance', 'CarrierDelay', 'WeatherDelay', 'NASDelay', 'SecurityDelay', 'LateAircraftDelay', 'DivAirportLandings'

]

# --- ANALYSIS 1: Top 10 most delayed airports ---
print("=== TOP 10 MOST DELAYED AIRPORTS (Departure)===")
top_delayed = (
    df.groupby ('Origin')['DepDelay']
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .round(4)

)
print(top_delayed)

# --- ANALYSIS 2: Cancellation rate by airline ---
print("\n=== CANCELLATION RATE BY AIRLINE ===")
cancel_rate = (
    df.groupby('Airline')['Cancelled']
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .round(4)

)
print(cancel_rate)

# --- ANALYSIS 4: Security delay flag ---
print("\n=== SECURITY DELAY FLAGS ===")
security_delays = df[df['SecurityDelay'] > 0]
print(f"Flights with security delays : {len(security_delays)}")
print(f"Average security delay : {security_delays['SecurityDelay'].mean().round(1)} minutes")
print(f"Maximum security delay : {security_delays['SecurityDelay'].max()} minutes")