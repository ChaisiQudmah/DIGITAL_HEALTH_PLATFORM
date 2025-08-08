import pandas as pd

print("🧪 Trying with ',' as delimiter")
try:
    mat_comma = pd.read_csv("student-mat.csv")
    print(mat_comma.head(2))
except Exception as e:
    print("Comma delimiter failed:", e)

print("\n🧪 Trying with ';' as delimiter")
try:
    mat_semicolon = pd.read_csv("student-mat.csv", sep=";")
    print(mat_semicolon.head(2))
except Exception as e:
    print("Semicolon delimiter failed:", e)
