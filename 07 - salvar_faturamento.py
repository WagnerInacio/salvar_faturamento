import os
import getpass
import pandas as pd

user = getpass.getuser()

pasta_origem = rf"C:\Users\{user}\TERRA TECNOLOGIA AGRICOLA\BASES BI - Documentos\1. BASES\2. BASES FATURAMENTO"
# pasta_destino = rf"C:\Users\{user}\OneDrive - TERRA TECNOLOGIA AGRICOLA\Documents\COD_PY\99 - Arquivos Grandes\01 - FATURAMENTO"
pasta_destino = rf" C:\Users\{user}\TERRA TECNOLOGIA AGRICOLA\IM_PRICING - Documentos\99 - DADOS PARA CONSULTA\01 - FATURAMENTO"

nome_arquivo_final = "FATURAMENTO_ACUMULADO.xlsx"
max_linhas_excel = 1_048_576

os.makedirs(pasta_destino, exist_ok=True)

arquivos_faturamento = [
    os.path.join(pasta_origem, f)
    for f in os.listdir(pasta_origem)
    if f.upper().startswith("FATURAMENTO") and f.lower().endswith(".xlsx")
]

if not arquivos_faturamento:
    print("⚠️ Nenhum arquivo FATURAMENTO encontrado.")
    exit()

print(f"📂 {len(arquivos_faturamento)} arquivos encontrados.")

lista_df = []

for arquivo in arquivos_faturamento:
    print(f"📄 Lendo: {os.path.basename(arquivo)}")
    df = pd.read_excel(arquivo)
    df["arquivo_origem"] = os.path.basename(arquivo)
    lista_df.append(df)

df_final = pd.concat(lista_df, ignore_index=True)

print(f"📊 Total de linhas consolidadas: {len(df_final):,}")

caminho_saida = os.path.join(pasta_destino, nome_arquivo_final)

with pd.ExcelWriter(caminho_saida, engine="xlsxwriter") as writer:
    for i in range(0, len(df_final), max_linhas_excel):
        df_parte = df_final.iloc[i:i + max_linhas_excel]
        nome_aba = f"FATURAMENTO_{i // max_linhas_excel + 1}"
        df_parte.to_excel(writer, sheet_name=nome_aba, index=False)
        print(f"📝 Aba criada: {nome_aba} ({len(df_parte):,} linhas)")

print("\n✅ FATURAMENTO acumulado criado com sucesso!")
