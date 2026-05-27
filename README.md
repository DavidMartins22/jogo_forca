# 🎮 Jogo da Forca em Python

Projeto desenvolvido em Python para um trabalho da faculdade, utilizando conceitos fundamentais de programação como:

- Funções
- Estruturas condicionais
- Estruturas de repetição
- Listas
- Conjuntos (`set`)
- Manipulação de strings
- Biblioteca `random`

---

# 📌 Sobre o Projeto

Este projeto consiste em uma versão simplificada do clássico **Jogo da Forca**, executado diretamente no terminal.

O jogador deve descobrir a palavra secreta digitando letras.  
A cada erro, o número de tentativas diminui até que:

- a palavra seja descoberta ✅
ou
- as tentativas acabem ❌

---

# 🚀 Tecnologias Utilizadas

- Python 3
- Biblioteca padrão `random`

---

# 📂 Estrutura do Código

O projeto foi dividido em funções para melhorar a organização e reutilização do código.

## `iniciar_jogo()`

Responsável por:

- Criar a lista de palavras
- Sortear uma palavra aleatória
- Criar a palavra oculta
- Inicializar as letras tentadas
- Definir o número de tentativas

### Retorno da função:

| Variável | Descrição |
|---|---|
| `palavra_secreta` | Palavra sorteada |
| `palavra_oculta` | Palavra escondida com `_` |
| `letras_tentadas` | Letras já utilizadas |
| `tentativas` | Quantidade de tentativas |

---

## `processar_tentativas()`

Responsável por:

- Verificar se a letra digitada existe na palavra
- Atualizar a palavra oculta
- Retornar se o jogador acertou ou não

### Parâmetros:

| Parâmetro | Descrição |
|---|---|
| `letra` | Letra digitada |
| `palavra_secreta` | Palavra correta |
| `palavra_oculta` | Estado atual da palavra |

### Retorno:

- `True` → letra correta
- `False` → letra incorreta

---

# ▶️ Como Executar o Projeto

## 1. Instale o Python

Baixe o Python no site oficial:

https://www.python.org/

## 2. Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

## 3. Acesse a pasta do projeto

```bash
cd nome-do-projeto
```

## 4. Execute o arquivo

```bash
python nome_do_arquivo.py
```

---

# 🎯 Exemplo de Execução

```bash
=================================
JOGO DA FORCA
=================================

Palavra: ______
Letras tentadas: set()
Tentativas restantes: 6

Digite uma letra: A
Letra correta!
```

---

# 🧠 Conceitos Aplicados

Este projeto utiliza diversos conceitos importantes da linguagem Python:

- Modularização com funções
- Uso de listas
- Uso de conjuntos (`set`)
- Estruturas de repetição (`while`)
- Estruturas condicionais (`if`)
- Manipulação de strings
- Entrada e saída de dados
- Sorteio aleatório com `random.choice()`

---

# 📚 Objetivo Acadêmico

O objetivo deste trabalho foi praticar os fundamentos da programação em Python através do desenvolvimento de um jogo interativo em terminal.

---

# 🔮 Melhorias Futuras

Algumas melhorias que podem ser implementadas futuramente:

- Interface gráfica
- Sistema de pontuação
- Níveis de dificuldade
- Mais palavras no banco de dados
- Desenho visual da forca
- Multiplayer
- Salvamento de ranking

---

# 👨‍💻 Autor

Desenvolvido por David Martins  
Projeto acadêmico em Python.