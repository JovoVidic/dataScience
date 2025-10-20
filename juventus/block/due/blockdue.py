'''
Created on Sep 30, 2025

@author: praxis Jovo Vidic
Uebungen Block 2
'''

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Datei einlesen
df = pd.read_excel("uebung_datenaufbereitung.xlsx", engine="openpyxl")


# Vorschau
print("Vorschau der Daten:")
print(df.head())

# Fehlende Werte
print("\nFehlende Werte pro Spalte:")
print(df.isnull().sum())

# Duplikate
duplicates = df.duplicated()
print(f"\nAnzahl Duplikate: {duplicates.sum()}")
if duplicates.any():
    print("\nDuplizierte Zeilen:")
    print(df[duplicates])

# Datentypen
print("\nDatentypen der Spalten:")
print(df.dtypes)

# Umsatz-Spalte bereinigen
def clean_umsatz(value):
    if isinstance(value, str):
        value = value.replace("CHF", "").replace(" ", "")
    try:
        return float(value)
    except:
        return np.nan

df["Umsatz_CHF"] = df["Umsatz_CHF"].apply(clean_umsatz)

# Kaufdatum vereinheitlichen
df["Kaufdatum"] = pd.to_datetime(df["Kaufdatum"], errors="coerce", dayfirst=True)

# Statistik Alter
print("\nStatistik zur Alter-Spalte:")
print(df["Alter"].describe())

# Boxplot Alter
plt.figure(figsize=(6, 4))
sns.boxplot(x=df["Alter"])
plt.title("Boxplot: Alter")
plt.xlabel("Alter")
plt.tight_layout()
plt.savefig("boxplot_alter.png")
plt.close()

# Zusammenfassung
print("\nBereinigte Datentypen:")
print(df.dtypes)

print("\nBereinigte Daten mit möglichen Formatfehlern oder fehlenden Werten:")
print(df)

# Speichern
df.to_excel("bereinigte_daten.xlsx", index=False)

print("\nAnalyse abgeschlossen. Bereinigte Daten wurden in 'bereinigte_daten.xlsx' gespeichert.")
print("Boxplot zur Alter-Spalte wurde als 'boxplot_alter.png' gespeichert.")
