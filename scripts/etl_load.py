import pandas as pd
import os
import sqlite3


#Load Data
df_results = pd.read_csv('data/raw/results.csv', na_values=['\\N'])
df_races = pd.read_csv('data/raw/races.csv', na_values=['\\N'])
df_drivers = pd.read_csv('data/raw/drivers.csv', na_values=['\\N'])
df_constructors = pd.read_csv('data/raw/constructors.csv', na_values=['\\N'])
df_status = pd.read_csv('data/raw/status.csv', na_values=['\\N'])

#Data Treatment
df_results['positions_gained'] = (df_results['grid'] - df_results['positionOrder']).where(df_results['grid'] > 0)
df_drivers['driver_name'] = df_drivers['forename'] + " " + df_drivers['surname']

#Load DataFrames into SQLite database
os.makedirs('data/processed', exist_ok=True)
conn = sqlite3.connect('data/processed/f1.db')

df_results.to_sql('results', conn, if_exists='replace', index=False)
df_races.to_sql('races', conn, if_exists='replace', index=False)
df_drivers.to_sql('drivers', conn, if_exists='replace', index=False)
df_constructors.to_sql('constructors', conn, if_exists='replace', index=False)
df_status.to_sql('status', conn, if_exists='replace', index=False)

conn.close()
print('DataFrames loaded into SQLite database successfully.')

print(df_results[['grid', 'positionOrder', 'positions_gained']].head(10))