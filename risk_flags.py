# risk_flags.py
# Automated Risk Indicator Detection
# Modeled on Airport Risk Intelligence Platform Logic 

import pandas as pd

# Load the data
df = pd.read_csv(
    'data_2023_jan.csv',
    sep=',',
    header=0,
    low_memory=False
)

# Name the Columns
df.columns = [
    'FlightDate', 'Airline', 'Origin', 'Dest', 'DepDelay', 'ArrDelay', 'Cancelled', 'CancellationCode', 'Diverted', 'Distance', 'CarrierDelay', 'WeatherDelay', 'NASDelay', 'SecurityDelay', 'lateAircraftDelay', 'DivAirportLandings'
]

# Storage for all flags 
flags = []

# --------------------------------------------------------------------------
# FLAG 1: Security Delay Spike
# Any flight delay more more than 60 mins for security 
# --------------------------------------------------------------------------

sec_spike = df[df['SecurityDelay'] > 60]
for _, row in sec_spike.iterrows():
    flags.append({
        'Flag': 'SECURITY DELAY SPIKE',
        'Severity': 'HIGH',
        'Airport': row ['Origin'],
        'Airline': row ['Airline'],
        'Detail': f"Security Delay of {row['SecurityDelay']} minutes"

    })
# ---------------------------------------------------------------------------
# FLAG 2: Airport With Chronic Delays 
# Airports averaging more than 45 mins departure delay
# ---------------------------------------------------------------------------
avg_delays = df.groupby('Origin')['DepDelay'].mean()
chronic =  avg_delays[avg_delays > 45]
for airport, avg in chronic.items(): 
    flags.append({
        'Flag': 'CHRONIC DELAY AIRPORT', 
        'Severity': 'MEDIUM', 
        'Airport': airport, 
        'Airline': 'ALL',
        'Detail': f"Average departure delay of {round(avg, 1)} minutes"
    })

# ----------------------------------------------------------------------------
# FLAG 3: High Cancelation Airport 
# Airports with more than 5% cancellation rate
# ----------------------------------------------------------------------------
cancel_rate = df.groupby('Origin')['Cancelled'].mean()
high_cancel = cancel_rate[cancel_rate > 0.05]
for airport, rate in high_cancel.items():
    flags.append({
        'Flag': 'HIGH CANCELLATION RATE',
        'Severity': 'HIGH',
        'Airport': airport,
        'Airline': 'All',
        'Detail': f"Cancellation rate of {round(rate*100,1)}%" 
        })

# ----------------------------------------------------------------------------
# OUTPUT : Display all flags 
# ----------------------------------------------------------------------------
flags_df = pd.DataFrame(flags)

print(f"AIRPORT INTELLIGENCE RISK REPORT")
print(f"Period: January 2023")
print(f"Total Flights Analyzed: {len(df):,}")
print(f"Total Risk Flags Raised: {len(flags_df)}")
print("=" * 60)

for severity in ['CRITICAL', 'HIGH', 'MEDIUM']:
    subset = flags_df[flags_df['Severity'] == severity]
    if len(subset) > 0:
        print(f"\n--- {severity} FLAGS ({len(subset)}) - - -")
        for _, flag in subset.iterrows():
            print(f"  [{flag['Flag']}] {flag['Airport']} | {flag['Detail']}")

print("\nEnd of risk report.")
flags_df.to_csv('risk_flags_output.csv', index=False)
print("Saved risk_flags_output.csv")