import os
import pandas as pd

# 1. Cargar dataset
BASE = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE, "MOTIF", "dataset", "motif_reports.csv")

print(f"📂 Buscando archivo en: {file_path}")

# Cargar con encoding robusto
encodings = ["utf-8", "latin1", "cp1252"]
df = None
for enc in encodings:
    try:
        df = pd.read_csv(file_path, encoding=enc)
        print(f"✅ Archivo cargado correctamente con encoding: {enc}")
        break
    except Exception as e:
        print(f"❌ Falló con {enc}: {e}")

if df is None:
    raise RuntimeError("No se pudo cargar el dataset.")

# 2. Explorar datos 
print("\n📊 Información del dataset:")
print(df.info())

print("\n🔍 Valores nulos por columna:")
print(df.isnull().sum())

print("\n📊 Principales familias de malware:")
print(df["Reported family"].value_counts().head(10))

print("\n🏢 Principales fuentes de reporte:")
print(df["Source"].value_counts().head(10))

# 4. Limpiar y transformar

# Manejar valores nulos
df["IOC URL (If any)"] = df["IOC URL (If any)"].fillna("No disponible")

# Eliminar duplicados
before = df.shape[0]
df = df.drop_duplicates()
after = df.shape[0]
print(f"\n🔍 Registros duplicados eliminados: {before - after}")

# Convertir fechas
df["Report date"] = pd.to_datetime(df["Report date"], errors="coerce")

# Normalizar texto en columnas categóricas
df["Reported family"] = df["Reported family"].str.lower()
df["Source"] = df["Source"].str.lower()

print("\n✅ Limpieza y transformación completadas.")






# --- Comprobaciones rápidas post-limpieza ---


nat_count = df["Report date"].isna().sum()
print(f"\n🗓️ Fechas inválidas (NaT) después de convertir: {nat_count}")
print("🔑 'File hash' es único:", df["File hash"].is_unique)
print("\n🔍 Nulos finales por columna:")
print(df.isna().sum())
print("\n🏷️ Top familias (normalizadas):")
print(df["Reported family"].value_counts().head(5))
print("\n🏢 Top fuentes (normalizadas):")
print(df["Source"].value_counts().head(5))




out_utf8 = os.path.join(BASE, "motif_reports_clean_utf8.csv")
df.to_csv(out_utf8, index=False, encoding="utf-8-sig")
print(f"\n💾 Guardado: {out_utf8} (utf-8-sig, recomendado para Excel)")


out_latin = os.path.join(BASE, "motif_reports_clean_latin1.csv")
df.to_csv(out_latin, index=False, encoding="latin1")
print(f"💾 Guardado: {out_latin} (latin1)")










# Fase de analisis de medidas estadisticas

import numpy as np

print("\n--- FASE 2: Estadísticos descriptivos ---")

# 1. Conteos de reportes por familia
familias_counts = df["Reported family"].value_counts()

# Tendencia central
media_familias = np.mean(familias_counts)
mediana_familias = np.median(familias_counts)
moda_familias = familias_counts.idxmax()

print(f"\n📌 Medidas de tendencia central (familias):")
print(f"Media: {media_familias:.2f} reportes por familia")
print(f"Mediana: {mediana_familias} reportes por familia")
print(f"Moda: {moda_familias} con {familias_counts.max()} reportes")

# Dispersión
rango = familias_counts.max() - familias_counts.min()
varianza = np.var(familias_counts)
desviacion = np.std(familias_counts)

print(f"\n📊 Medidas de dispersión (familias):")
print(f"Rango: {rango}")
print(f"Varianza: {varianza:.2f}")
print(f"Desviación estándar: {desviacion:.2f}")

# Comparación entre variables: familias y fuentes
fuentes_counts = df["Source"].value_counts()

print("\n🔎 Comparación familias vs fuentes (top 5):")
print("Familias más reportadas:\n", familias_counts.head(5))
print("\nFuentes más activas:\n", fuentes_counts.head(5))

# Outliers: identificar familias o fuentes con valores muy altos
umbral_outlier = media_familias + 2 * desviacion
outliers = familias_counts[familias_counts > umbral_outlier]

print("\n⚠️ Outliers detectados en familias:")
print(outliers)
