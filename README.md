**Análise de Dados da Fórmula 1 (Era Moderna)**

Projeto de análise de dados end-to-end utilizando Python, SQL e Power BI / Excel para investigar performance de pilotos, domínio de equipes, eficiência em corrida e confiabilidade na Fórmula 1.

Status do projeto: Em desenvolvimento

**Contexto e Objetivo**

Na Fórmula 1, o resultado de um piloto depende fortemente do desempenho do carro, da estratégia e da confiabilidade mecânica. Este projeto busca transformar dados históricos de corridas em indicadores objetivos para responder às seguintes perguntas:

Domínio e Performance: Quais equipes e pilotos tiveram melhor aproveitamento (vitórias, pódios e pontos por corrida) na era moderna (2014–2024)?
Piloto vs. Carro (Duelo Interno): Comparando companheiros de equipe na mesma temporada, quem mais superou o colega em corridas?
Eficiência em Corrida: Quais pilotos mais ganham posições entre a largada (grid) e a bandeirada (positionOrder)?
Confiabilidade (DNFs): Quais equipes mais abandonam corridas e qual a proporção entre falhas mecânicas e acidentes?

**Tecnologias Utilizadas**
Python (pandas, sqlite3) — Ingestão, limpeza de dados (tratamento de nulos \N, tipagem) e carga no banco relacional.
SQL (SQLite) — Modelagem, consultas analíticas (JOIN, CASE WHEN, CTE, Window Functions) e criação de views para o dashboard.
Power BI / Excel — Modelagem estrela, medidas em DAX e construção de dashboard interativo.

**Fonte dos Dados**
Dataset: Formula 1 World Championship (1950 - 2024) — Kaggle (baseado na Ergast API).
Tabelas principais utilizadas:
results.csv — Resultados por piloto e corrida (tabela fato)
races.csv — Informações de cada GP e temporada
drivers.csv — Dados dos pilotos
constructors.csv — Dados das equipes
status.csv — Status de conclusão ou motivo de abandono (DNF)
