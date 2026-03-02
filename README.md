# salvar_faturamento.py

Descrição
- Script responsável por salvar/registrar dados de faturamento extraídos ou calculados em arquivos de saída (Excel/Parquet/CSV) e/ou em uma base local.

Funcionalidade principal
- Recebe dados de faturamento (planilhas, CSVs ou DataFrames) e realiza validações básicas (tipos, colunas obrigatórias, valores nulos).
- Normaliza campos relevantes (datas, valores numéricos, códigos de cliente/produto).
- Agrega ou transforma colunas conforme regras de negócio (ex.: soma por nota, conversão de moeda, cálculo de impostos).
- Persiste o resultado em formatos apropriados (ex.: `.xlsx`, `.parquet`, `.csv`) em pastas organizadas por data ou categoria.
- Gera logs ou relatórios resumidos com contagem de registros processados e possíveis inconsistências.

Pré-requisitos
- Python 3.8+
- Pacotes sugeridos: `pandas`, `openpyxl`, `pyarrow` (se usar Parquet)
- Ambiente virtual recomendado (venv/conda)

Instalação rápida
```powershell
python -m venv venv
& .\venv\Scripts\Activate.ps1
pip install pandas openpyxl pyarrow
```

Uso (exemplo genérico)
- Executar o script fornecendo caminhos de entrada e saída (ajuste conforme a implementação do script):

```powershell
python "01 - SCRIPT PYTHON/07 - salvar_faturamento.py" --input faturamento.xlsx --output ./02 - PARQUET/01 - FATURAMENTO/
```

Parâmetros comuns (sugeridos)
- `--input`: arquivo de entrada (CSV/Excel) ou pasta com arquivos de faturamento.
- `--output`: pasta ou arquivo de saída para salvar os resultados.
- `--format`: formato de saída (`xlsx`, `parquet`, `csv`).
- `--date-col`: nome da coluna de data (para particionar/ordenar).
- `--mode`: `overwrite` ou `append` (comportamento ao salvar).
- `--dry-run`: executa validações sem gravar arquivos.

Saída
- Arquivo(s) de faturamento tratados no formato escolhido e um relatório sumarizado (opcional) com status e números processados.

Erros comuns e soluções rápidas
- Falta de dependências: instale `pandas` e `openpyxl` / `pyarrow`.
- Colunas ausentes: verifique se as colunas obrigatórias (ex.: `data`, `valor`, `cliente`, `produto`) estão presentes.
- Problemas de formato de data/valor: padronize o formato na origem ou aplique parsing no script.

Melhorias recomendadas
- Adicionar `argparse` com `--help` para documentar parâmetros no próprio script.
- Incluir logging (`logging`) com níveis e opção de arquivo de log.
- Suportar um modo `--config` para carregar regras de transformação externas (YAML/JSON).
- Adicionar testes automáticos para validação de regras de negócio.

Contato
- Para dúvidas ou sugestões, atualizar o repositório ou abrir uma issue.
