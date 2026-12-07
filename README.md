# 🎬 Player de Filmes em Python

Um gerenciador de playlist de filmes simples e eficaz baseado em linha de comando que permite catalogar filmes, simular sua reprodução, acompanhar a contagem de visualizações e salvar sua biblioteca utilizando arquivos CSV.

---

## 🏛️ Arquitetura das Classes

### 🎥 Classe `Movie`
Responsável por representar os filmes individualmente com seus respectivos metadados.

* **Atributos:**
  * `title` (str): Título do filme.
  * `synopsis` (str): Sinopse ou breve descrição do filme.
  * `genre` (str): Gênero do filme.
  * `year` (int): Ano de lançamento.
  * `director` (str): Diretor do filme.
  * `label` (str): Distribuidora ou estúdio do filme.
  * `watched_count` (int): Contador de quantas vezes o filme foi reproduzido.

### 📦 Classe `Library`
Gerencia a coleção de filmes, as interações do usuário, os controles de reprodução e a persistência dos dados.

* **Principais Funcionalidades:**
  * Controla a lista de filmes e o estado atual da reprodução.
  * Interface interativa de player via console (Play, Pause, Stop, Desligar).
  * Capacidade de importar e exportar arquivos CSV.

---

## 🚀 Início Rápido e Exemplos de Uso

### 1. Inicializar e Adicionar Filmes
```python
# Instanciando a biblioteca
library = Library()

# Criando novas instâncias de filmes
filme_1 = Movie("Justino em Ação")
filme_2 = Movie("Inception")

# Adicionando os filmes à biblioteca
library.add(filme_1)
library.add(filme_2)
```

### 2. Remover um Filme
```python
# Remove um filme específico da biblioteca
library.remove(filme_1)
```

### 3. Iniciar o Player Interativo
```python
# Inicia a reprodução e interage através do console
library.play()
```

### 4. Persistência de Dados (CSV)
```python
# Exportar a biblioteca para um arquivo CSV
library.export_csv("movies.csv")

# Importar a biblioteca a partir de um arquivo CSV
library.import_csv("movies.csv")
```

### 5. Gerar Relatório de Visualizações
```python
# Exibe o relatório de quantas vezes cada filme foi assistido
library.watch_report()
```
