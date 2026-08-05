###### IMPORTANDO A BIBLIOTECA ######
import pandas as pd

###### CRREGANDO OS DADOS #####

# Definindo o caminho do arquivo
dados = r"D:\Meus\Codigos\Analises\Dados(cases)\Viagens_dos_servidores_publicos_2025\Viagem_2025.csv"
# Carregando os dados garantindo que o pandas não esteja sobrescrito
df_viagens = pd.read_csv(dados, encoding="Windows-1252", sep=";")
pd.set_option("display.max_columns", None)
# Visualizando o resultado
df_viagens
df_viagens.info()

##### COMEÇANDO A FAZER O ETL #####
# --------------------------------------------------------------------------------
# Transformando os dados de "Nome do órgão superior" para maiúsculo e substituindo "MINISTÉRIO" por "MIN." e "BANCO CENTRAL DO BRASIL" por "B.C. DO BRASIL"
df_viagens['Nome do órgão superior'] = df_viagens['Nome do órgão superior'].str.upper().str.replace('MINISTÉRIO', 'MIN.').str.replace('BANCO CENTRAL DO BRASIL', 'B.C. DO BRASIL')
# Visualizando o resultado
df_viagens
df_viagens.dtypes

# --------------------------------------------------------------------------------
# Para cada data informada abaixo, faça a seguinte operação:
for data in ['Período - Data de início', 'Período - Data de fim']:
	# Se a data tiver um valor diferente do tipo datetime64[ns]:
	if df_viagens[data].dtype != 'datetime64[ns]':
		# Faca a conversao da data para datetime
		df_viagens[data] = df_viagens[data].astype('datetime64[ns]')
# Visualizando o resultado
df_viagens.dtypes

# --------------------------------------------------------------------------------
# Para cada coluna informada abaixo, faça a seguinte operação:
for coluna in ['Valor diárias', 'Valor passagens', 'Valor devolução', 'Valor outros gastos']:
	# Se a COLUNA tiver um valor diferente do tipo float64:
	if df_viagens[coluna].dtype != 'float64':
		#  Faca a substituição da , pelo . para que o pandas reconheça o valor como float, assim consigo definir os valores como decimais
		df_viagens[coluna] = df_viagens[coluna].str.replace(",", ".").astype("float") 
# Visualizando o resultado
df_viagens.dtypes

# --------------------------------------------------------------------------------
# Definindo uma funcao para formatar os valores
def formata_moeda(valor):
	if pd.isna(valor):
		return ""
	# Retornar o valor formatado como moeda brasileira
	return f"{valor:,.2f}".replace(".", "X").replace(",", ".").replace("X", ",")
# Visualizando o resultado
df_viagens.dtypes

# --------------------------------------------------------------------------------
# Criando uma nova coluna com a soma de todas as despesas
df_viagens['Despesas'] = df_viagens['Valor diárias'] + df_viagens['Valor passagens'] + df_viagens['Valor devolução'] + df_viagens['Valor outros gastos']
df_viagens

##### APLICANDO AS ANALISES NO DATAFRAME #####

# --------------------------------------------------------------------------------
# Quantidade de viagens por órgão
df_viagens_por_orgao = df_viagens["Nome do órgão superior"].value_counts()
# Percentual de viagens por órgão
df_percentual_orgao = df_viagens["Nome do órgão superior"].value_counts(normalize=True).round(4)*100 # pyrefly: ignore [unsupported-operation]
# Definindo uma funcao para formatar percentual
def formata_percentual(percentual1):
	if pd.isna(percentual1):
		return ""
	return f"{percentual1:,.2f}".replace(".", "X").replace(",", ".").replace("X", ",")

# Combinando percentual (na frente) e quantidade em uma tabela única
df_orgao_combinado = pd.concat([df_viagens_por_orgao, df_percentual_orgao], axis=1).reset_index()
# redefinindo o nome das colunas
df_orgao_combinado.columns = ['Órgão', 'Quantidade', 'Percentual']

# Visualizando o resultado
df_orgao_combinado

# --------------------------------------------------------------------------------
# Valor total por orgao
df_total_gastos = df_viagens.groupby('Nome do órgão superior')['Despesas'].sum()
df_total_gastos

# --------------------------------------------------------------------------------
# Média de gastos por órgão
df_media_gastos = df_viagens.groupby('Nome do órgão superior')['Despesas'].mean()
df_media_gastos

# --------------------------------------------------------------------------------
# Quantidade de viagens por cargo
df_viagens_por_cargo = df_viagens["Cargo"].value_counts()
# Percentual de viagens por cargo: fazendo a soma das viagens por cargo, dividindo pelo total de viagens e multiplicando por 100 e arredondando para 4 casas decimais
df_viagens_por_cargo_percentual = df_viagens["Cargo"].value_counts(normalize=True).round(4)*100 # pyrefly: ignore [unsupported-operation]
# Valor total de gastos por cargo (bruto)
df_viagens_por_cargo_valor = df_viagens.groupby('Cargo')['Despesas'].sum()
# definindo uma funcao para formatar percentual, usando a variavel percentual:
def formata_percentual(percentual):
	if pd.isna(percentual):
		return ""
	# Retorna o valor formatado como porcentagem
	return f"{percentual:,.2f}".replace(".", "X").replace(",", ".").replace("X", ",")
# Combinando percentual, quantidade e valor em uma tabela única (valores brutos numéricos)
df_cargo_combinado = pd.concat([df_viagens_por_cargo_percentual, df_viagens_por_cargo, df_viagens_por_cargo_valor], axis=1).reset_index()
df_cargo_combinado.columns = ['Cargo','Percentual', 'Quantidade', 'Valor Total']

# criando um filtro para remover os valores menores que 0,01% (comparação numérica)
filtro = df_cargo_combinado['Percentual'] >= 0.01
# criando um filtro para pegar cargos tecnicos
filtro_tecnico = df_cargo_combinado['Cargo'].str.startswith('TECNICO', na=False)

# Criando um DataFrame formatado para exibição
df_cargo_combinado_formatado = df_cargo_combinado.copy()
df_cargo_combinado_formatado['Percentual'] = df_cargo_combinado['Percentual'].apply(formata_percentual)
df_cargo_combinado_formatado['Valor Total'] = df_cargo_combinado['Valor Total'].apply(formata_moeda)

# Visualizando o resultado filtrado
print(f"\nViagens por cargo (Percentual >= 0,01%):\n{df_cargo_combinado_formatado[filtro].to_string()}")

# --------------------------------------------------------------------------------
# Visualizando viagens específicas
filtro_especifico = df_cargo_combinado_formatado[filtro_tecnico & filtro].reset_index(drop=True)
print(f"\nViagens por cargo técnico:\n{filtro_especifico.to_string()}")

# --------------------------------------------------------------------------------
# Valor total de gastos por função
df_viagens_funcao = df_viagens.groupby('Descrição Função')['Despesas'].sum()
print(f"\nViagens por Função:\n{df_viagens_funcao.apply(formata_moeda)}")

# --------------------------------------------------------------------------------
# Valor total de gastos por destino
df_viagens_destino = df_viagens.groupby('Destinos')['Despesas'].sum()
print(f"\nViagens por Destinos:\n{df_viagens_destino.apply(formata_moeda)}")

# --------------------------------------------------------------------------------
# Criando um filtro para remover os valores menores que 100.000,00
filtro_maior_valor = df_viagens.groupby('Cargo')['Despesas'].sum().reset_index()
filtro_valores = filtro_maior_valor['Despesas'] >= 100000.00
# Criando cópia ordenada numericamente antes de formatar os registros filtrados
filtro_maior_valor_formatado = filtro_maior_valor[filtro_valores].sort_values('Despesas', ascending=False).copy()
filtro_maior_valor_formatado['Despesas'] = filtro_maior_valor_formatado['Despesas'].apply(formata_moeda)
# Visualizando o resultado
print(f"\nMaiores valores de viagens por cargo (>= R$ 100.000,00):\n{filtro_maior_valor_formatado.to_string()}")

# --------------------------------------------------------------------------------
# dropna = False mostra todos os valores, inclusive os nulos, para os cargos
# fillna para substituir os nulos por "Não informado":
df_viagens["Cargo"] = df_viagens["Cargo"].fillna("Não informado")
print("\n", df_viagens["Cargo"])

# --------------------------------------------------------------------------------
