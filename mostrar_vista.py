import os
import pandas as pd

# Ruta base del proyecto
base_path = os.path.dirname(os.path.abspath(__file__))

# Ruta correcta dentro de MOTIF
file_path = os.path.join(base_path, "MOTIF", "dataset", "motif_reports.csv")

print(f"📂 Buscando archivo en: {file_path}")

if os.path.exists(file_path):
    print("✅ Archivo encontrado, cargando con pandas...\n")
    df = pd.read_csv(file_path, encoding="latin1")  # Usa latin1 para evitar errores
    print(df.head())  # Muestra las primeras filas
else:
    print("❌ No se encontró el archivo en la ruta indicada.")



print(df.shape)  # (filas, columnas)



print(df.columns.tolist())

df.head(20).to_excel("vista_previa.xlsx", index=False)
df.head(20).to_html("vista_previa.html", index=False)




# ANALISIS DE VARIABLES, PROBLEMAS Y DISTRIBUCIONES FINALES
import os
import pandas as pd

# Ruta al archivo
BASE = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE, "MOTIF", "dataset", "motif_reports.csv")

# Cargar CSV
df = pd.read_csv(file_path, encoding="latin1")

# --- 1. Tipos de variables ---
print("\n📌 Información general del dataset:")
print(df.info())

# --- 2. Revisión de valores nulos ---
print("\n🔍 Valores nulos por columna:")
print(df.isnull().sum())

# --- 3. Distribuciones iniciales ---
print("\n📊 Principales familias de malware:")
print(df["Reported family"].value_counts().head(10))

print("\n🏢 Principales fuentes de reporte:")
print(df["Source"].value_counts().head(10))

# Convertir fechas
df["Report date"] = pd.to_datetime(df["Report date"], errors="coerce")

print("\n📅 Rango de fechas en los reportes:")
print(df["Report date"].min(), " → ", df["Report date"].max())
