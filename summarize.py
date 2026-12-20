import pandas as pd

df = pd.read_csv('data_2023_jan.csv', sep=',', header=0, low_memory=False)

df.columns = [
    'FlightDate', 'Airline', 'Origin', 'Dest',
    'DepDelay', 'ArrDelay', 'Cancelled',
    'CancellationCode', 'Diverted', 'Distance',
    'CarrierDelay', 'WeatherDelay', 'NASDelay',
    'SecurityDelay', 'LateAircraftDelay',
    'DivAirportLandings'
]
df['HasSecurityDelay'] = df['SecurityDelay'] > 0
summary = df.groupby('Origin').agg(
    Flights=('Origin', 'count'),
    AvgDepDelay=('DepDelay', 'mean'),
    CancelRate=('Cancelled', 'mean'),
    SecurityDelays=('HasSecurityDelay', 'sum')
).round(2).reset_index()
summary = summary[summary['Flights'] >= 30]
summary.to_csv('airport_summary.csv', index=False)

print("Airports in summary:", len(summary))
print("\nTop 10 by average departure delay:")
print(summary.sort_values('AvgDepDelay', ascending=False).head(10))
print("\nSaved airport_summary.csv")