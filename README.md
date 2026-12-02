# DriveMath

Aplicação educacional para explorar **funções, limites, derivadas, integrais, vetores e matrizes**, além de simuladores de **movimento retilíneo uniformemente variado (MRUV)** e estimativa de distância entre coordenadas para diferentes meios de transporte. O objetivo é mostrar, de forma visual e interativa, como a matemática descreve situações do dia a dia.

> **Trabalho avaliativo AP2.** Este README reúne a documentação exigida: problema, objetivos, integrantes, tecnologias, instalação e execução, arquitetura, exemplos, conteúdos matemáticos com justificativas, testes e o registro do uso de IA.

---

## Sumário

1. [Problema](#1-problema)
2. [Objetivos](#2-objetivos)
3. [Integrantes](#3-integrantes)
4. [Tecnologias](#4-tecnologias)
5. [Instalação e execução](#5-instalação-e-execução)
6. [Arquitetura e estrutura do projeto](#6-arquitetura-e-estrutura-do-projeto)
7. [API](#7-api)
8. [Conteúdos e justificativas matemáticas](#8-conteúdos-e-justificativas-matemáticas)
9. [Simulador MRUV](#9-simulador-mruv)
10. [Exemplos de entrada e saída](#10-exemplos-de-entrada-e-saída)
11. [Capturas de tela](#11-capturas-de-tela)
12. [Testes](#12-testes)
13. [Uso de Inteligência Artificial](#13-uso-de-inteligência-artificial)
14. [Histórico de commits](#14-histórico-de-commits)
15. [Vetores, matrizes e distâncias](#15-vetores-matrizes-e-distâncias)

---

## 1. Problema

Conceitos como limite, derivada e integral costumam ser aprendidos apenas de forma algébrica, o que dificulta enxergar o significado de cada resultado. Ao mesmo tempo, ferramentas de cálculo simbólico existentes mostram só a resposta final, sem relacionar a matemática com uma situação concreta.

O DriveMath busca resolver isso: o estudante digita uma expressão, vê o resultado calculado, o gráfico correspondente e, no simulador, enxerga como **posição, velocidade e aceleração** de um veículo se conectam por meio de derivadas e integrais.

## 2. Objetivos

**Objetivo geral:** desenvolver uma aplicação web que apoie o estudo de Cálculo e Física básica com cálculos confiáveis e visualização gráfica.

**Objetivos específicos:**

- Avaliar e representar graficamente cinco modelos de função (constante, afim, linear, quadrática e exponencial).
- Calcular limites bilaterais e laterais, identificando divergência e limites laterais incompatíveis.
- Calcular derivadas de primeira e segunda ordem, indicando a regra de derivação aplicada.
- Calcular integrais definidas e indefinidas.
- Simular o MRUV, distinguindo **deslocamento** de **distância percorrida**.
- Efetuar operações com vetores e matrizes e estimar distância e duração de viagens a partir de coordenadas geográficas.
- Validar entradas com segurança (sem executar código arbitrário) e testar os cálculos com testes automatizados.

## 3. Integrantes

- Francisco Lopes
- Kauã Loggans
- Maciel Gonzaga
- Ulisses

## 4. Tecnologias

| Camada | Tecnologia | Uso |
| --- | --- | --- |
| Backend | Python 3.10+ | Linguagem principal |
| Backend | Flask | API HTTP e entrega da interface |
| Cálculo | SymPy | Limites, derivadas e integrais simbólicas |
| Frontend | HTML, CSS e JavaScript | Interface responsiva |
| Gráficos | Chart.js | Gráficos de funções e do simulador |
| Testes | `unittest` | Verificação dos cálculos |

As dependências Python estão listadas em `requirements.txt`.

## 5. Instalação e execução

**Requisitos:** Python 3.10 ou superior e `pip`.

```bash
# 1. Clonar o repositório
git clone <URL-DO-REPOSITORIO>
cd DriveMath

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux:        source .venv/bin/activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Executar a aplicação
python -m backend.app
```

No Windows, também é possível dar dois cliques em `iniciar.bat`.

Depois, abra no navegador: http://127.0.0.1:5000 (**não** abra o `index.html` direto do disco: ele depende do servidor Flask para carregar CSS, JS e a API).

> Os gráficos usam a biblioteca Chart.js carregada por CDN, então é preciso estar conectado à internet ao abrir a interface.

## 6. Arquitetura e estrutura do projeto

```text
DriveMath/
├── backend/
│   ├── app.py              # Criação da aplicação Flask e registro das rotas
│   ├── calculations/       # Motor matemático, separado por assunto
│   ├── routes/             # Validação das entradas e endpoints HTTP
│   └── tests/              # Testes automatizados dos cálculos
├── docs/img/               # Capturas de tela para o README
├── frontend/
│   ├── index.html          # Interface (simulador e módulos de cálculo)
│   ├── css/style.css       # Estilos responsivos
│   └── js/app.js           # Chamadas à API e gráficos Chart.js
├── iniciar.bat             # Atalho para Windows: instala e liga o servidor
├── requirements.txt        # Dependências
└── README.md
```

**Fluxo geral:** a interface envia os dados em JSON para a API → a rota valida a entrada → o módulo de cálculo correspondente processa com SymPy → a resposta volta em JSON → o frontend exibe resultados e gráficos.

**Decisão de segurança:** as expressões digitadas são lidas por uma **gramática restrita** (operações aritméticas, potências e funções matemáticas conhecidas). Elas **não** são executadas como código Python, o que evita injeção de código.

## 7. API

| Método e rota | Função |
| --- | --- |
| `POST /api/functions` | Avalia um dos cinco modelos de função e gera tabela e pontos do gráfico |
| `POST /api/limits` | Calcula limite bilateral, à esquerda ou à direita |
| `POST /api/derivatives` | Calcula a primeira derivada e, opcionalmente, a segunda |
| `POST /api/integrals` | Calcula integral definida ou indefinida |
| `POST /api/simulation` | Simula o MRUV com deslocamento, distância percorrida e pontos dos gráficos |
| `POST /api/vectors` | Soma, subtração, produto escalar/vetorial, módulo, ângulo e multiplicação por escalar |
| `POST /api/matrices` | Soma, subtração, multiplicação, transposta e determinante de matrizes |
| `POST /api/travel` | Distância geográfica por Haversine e estimativa de tempo de viagem |

## 8. Os quatro conteúdos e justificativas matemáticas

### 8.1 Funções

Modelos implementados:

| Modelo | Forma | Observações |
| --- | --- | --- |
| Constante | f(x) = c | Gráfico é uma reta horizontal |
| Afim | f(x) = ax + b | Reta com coeficiente angular a e linear b |
| Linear | f(x) = ax | Caso da afim com b = 0, passa pela origem |
| Quadrática | f(x) = ax² + bx + c | Parábola; vértice em x = −b/(2a), raízes por Bhaskara |
| Exponencial | f(x) = a·bˣ, b > 0 e b ≠ 1 | Crescimento (b > 1) ou decaimento (0 < b < 1) |

**Justificativa:** esses cinco modelos cobrem os principais comportamentos estudados no início do Cálculo (crescimento constante, variação proporcional, concavidade e crescimento exponencial). A aplicação avalia cada função em um intervalo, monta a tabela de valores e amostra pontos para o gráfico.

### 8.2 Limites

O limite descreve o valor do qual f(x) se aproxima quando x se aproxima de um ponto, sem exigir que a função esteja definida nele.

- **Bilateral:** existe se, e somente se, os limites laterais existem e são iguais: lim x→a⁻ f(x) = lim x→a⁺ f(x).
- **Lateral à esquerda (a⁻) e à direita (a⁺):** aproximação por um dos lados.
- **Divergência:** quando f(x) cresce ou decresce sem limitação (±∞), o limite não é um número real.

**Justificativa:** limites laterais são essenciais para detectar descontinuidades. O módulo usa SymPy para calcular cada lado e **compara os resultados**, informando quando o limite bilateral não existe por laterais incompatíveis.

### 8.3 Derivadas

A derivada mede a taxa de variação instantânea:

> f′(x) = lim h→0 [f(x + h) − f(x)] / h

Regras identificadas pela aplicação conforme a estrutura da expressão: potência, soma, produto, quociente, cadeia, exponencial e funções trigonométricas.

**Justificativa:** a primeira derivada indica crescimento/decrescimento e inclinação da reta tangente; a segunda indica concavidade. No simulador, v(t) = s′(t) e a = v′(t) = s″(t), ligando o conteúdo à Física.

### 8.4 Integrais

A integral é a operação inversa da derivada e mede acúmulo:

- **Indefinida:** ∫ f(x) dx = F(x) + C, em que F′(x) = f(x).
- **Definida:** ∫ de a até b de f(x) dx = F(b) − F(a) (Teorema Fundamental do Cálculo).

**Justificativa:** a integral definida corresponde à área sob a curva e, no movimento, à variação acumulada: ∫ v(t) dt é o deslocamento e ∫ a(t) dt é a variação de velocidade.

## 9. Simulador MRUV

No movimento retilíneo uniformemente variado, a aceleração a é constante:

| Grandeza | Fórmula |
| --- | --- |
| Aceleração | a(t) = a |
| Velocidade | v(t) = v₀ + a·t |
| Posição | s(t) = s₀ + v₀·t + a·t²/2 |

**Relação com o Cálculo:**

- v(t) = s′(t), pois a derivada de s₀ + v₀t + at²/2 é v₀ + at.
- a(t) = v′(t) = s″(t) = a.
- s(t) é obtida integrando v(t), e v(t) integrando a(t).

**Deslocamento × distância percorrida:** o deslocamento é s(t) − s₀ (pode ser zero ou negativo). A distância percorrida é o total realmente andado: ela é acumulada **por trechos monotônicos**, ou seja, separando os intervalos antes e depois do instante em que a velocidade zera e o sentido inverte (t = −v₀/a, quando positivo).

## 10. Exemplos de entrada e saída

Exemplos conferidos manualmente (os valores abaixo seguem a matemática; o JSON retornado pela API contém também tabelas e pontos para gráfico).

| Módulo | Entrada | Saída esperada |
| --- | --- | --- |
| Função quadrática | f(x) = x² − 4x + 3 | Raízes x = 1 e x = 3; vértice (2, −1) |
| Função exponencial | f(x) = 2ˣ, x = 3 | f(3) = 8 |
| Limite bilateral | lim x→1 de (x² − 1)/(x − 1) | 2 |
| Limite lateral à direita | lim x→0⁺ de 1/x | +∞ |
| Limite lateral à esquerda | lim x→0⁻ de 1/x | −∞ (bilateral não existe) |
| Derivada | f(x) = x³ + 2x | f′(x) = 3x² + 2; f″(x) = 6x |
| Integral indefinida | ∫ x² dx | x³/3 + C |
| Integral definida | ∫ de 0 a 2 de x² dx | 8/3 |
| MRUV | s₀ = 0, v₀ = 10, a = −5, t = 0 a 4 | Inversão em t = 2 (s = 10); s(4) = 0; deslocamento = 0; distância percorrida = 20 |

## 11. Capturas de tela

> **A preencher pelo grupo:** adicionar as imagens na pasta `docs/img/` e referenciá-las abaixo.

```markdown
![Tela de funções](docs/img/funcoes.png)
![Tela de limites](docs/img/limites.png)
![Tela de derivadas](docs/img/derivadas.png)
![Tela de integrais](docs/img/integrais.png)
![Simulador MRUV](docs/img/simulador-mruv.png)
```

## 12. Testes

Para executar os testes matemáticos:

```bash
python -m unittest discover -s backend/tests
```

Os testes em `backend/tests/test_calculations.py` verificam:

- a tabela da função quadrática;
- limite bilateral que não existe (laterais incompatíveis);
- derivada;
- integral definida;
- distância percorrida diferente do deslocamento quando o veículo inverte o sentido no MRUV.

## 13. Uso de Inteligência Artificial

### 13.1 Declaração

**Houve uso de IA neste projeto.** Utilizamos ferramentas de IA como **apoio**, e **não** para fazer o trabalho por nós. A IA ajudou a organizar ideias, sugerir estruturas de código e esclarecer dúvidas, mas o grupo foi responsável por:

- entender os conteúdos de Cálculo e Física envolvidos;
- decidir o escopo, a arquitetura e as funcionalidades;
- revisar, testar e corrigir todo o código e todos os cálculos sugeridos;
- conferir manualmente os resultados matemáticos;
- escrever e revisar esta documentação.

Nenhum resultado gerado por IA foi aceito sem revisão e validação humana.

### 13.2 Registro dos prompts

> **A preencher pelo grupo com os prompts reais.** Cada linha deve descrever um uso verdadeiro da IA. Não invente registros: se um item não ocorreu, remova-o.

| Nº | Ferramenta | Objetivo | Texto do prompt | Resultado obtido | Ajustes feitos | Validação humana |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | _(ex.: Claude)_ | _(ex.: estruturar o backend Flask)_ | _(colar o texto do prompt)_ | _(resumo do que a IA devolveu)_ | _(o que o grupo alterou)_ | _(como conferiu: testes, cálculo à mão, execução)_ |
| 2 | | | | | | |
| 3 | | | | | | |

### 13.3 Como validamos o que a IA sugeriu

- Execução dos testes automatizados (`python -m unittest discover -s backend/tests`).
- Conferência manual de cada exemplo da seção 10 por cálculo à mão.
- Revisão do código linha a linha pelo grupo, com ajustes onde necessário.
- Teste da interface no navegador com entradas válidas e inválidas.

## 14. Histórico de commits

O repositório mantém o histórico de commits com registros progressivos e mensagens descritivas, mostrando a evolução do projeto (estrutura inicial, módulos de cálculo, rotas, interface, simulador, testes e documentação). Para consultar:

```bash
git log --oneline
```

## 15. Vetores, matrizes e distâncias

### Vetores

O módulo aceita vetores de mesma dimensão (até 20 componentes) e calcula soma, diferença, produto escalar, norma (módulo), ângulo entre eles e multiplicação por escalar. Para vetores de três componentes, também calcula o produto vetorial. O ângulo não é definido quando algum dos vetores é nulo.

### Matrizes

As matrizes são informadas em formato JSON, com até 8 linhas e colunas. A aplicação verifica as dimensões e calcula transposta e determinante para matrizes quadradas. Soma e subtração requerem dimensões iguais; multiplicação requer que o número de colunas da primeira seja igual ao número de linhas da segunda.

### Distância de viagem

Na interface, selecione a cidade de partida e a cidade de destino entre as capitais disponíveis. As coordenadas geográficas dessas cidades são usadas internamente pela fórmula de Haversine, que considera a curvatura aproximada da Terra. Para avião, essa distância representa a estimativa em linha reta. Para carro, ônibus e caminhada, aplica-se um fator de trajeto configurável à distância direta, pois trajetos reais seguem vias. O tempo é distância estimada dividida pela velocidade média. A velocidade e o fator podem ser ajustados nas opções avançadas. Não há consulta a mapas, estradas, rotas aéreas ou trânsito em tempo real; os resultados terrestres e os tempos são estimativas matemáticas.

A tela inicial permite escolher entre os seis módulos. Dentro de um módulo, **Todos os conteúdos** retorna à seleção. O botão no cabeçalho alterna entre tema claro e escuro e guarda a preferência neste navegador. Na simulação de viagem, o ícone corresponde ao transporte selecionado; é possível arrastá-lo ou usar o controle de posição para avançar e voltar no trajeto.

Exemplo: São Paulo (−23.5505, −46.6333) até Rio de Janeiro (−22.9068, −43.1729) tem aproximadamente 361 km em linha reta. Com fator de trajeto 1,25, a estimativa terrestre é aproximadamente 451 km. A 80 km/h de média, o tempo matemático estimado é cerca de 5 h 38 min.
