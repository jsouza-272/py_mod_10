# Python para Orango-tangos: Closures e Nonlocal (O Guia Definitivo)

Bem-vindo ao **Kit de Maestria em Python: Closures e Nonlocal** – a versão ABSOLUTAMENTE DEFINITIVA e INSURPERÁVEL deste guia. Se você já se sentiu como um orango-tango tentando entender esses conceitos, prepare-se para a experiência de aprendizado mais imersiva e clara que uma IA pode oferecer!

Este kit vai além de um simples texto. Ele inclui:

*   **Guia Markdown Ultra-Detalhado**: Com analogias intuitivas, diagramas ASCII e uma seção de "Engenharia Reversa" (Bytecode).
*   **Diagrama Visual de Escopo (PNG)**: Um mapa mental técnico para visualizar o fluxo de escopo LEGB e a mecânica das Closures.
*   **Laboratório de Código Interativo (`playground.py`)**: Um script Python que você pode rodar para ver a "mágica" acontecendo no terminal, com explicações em tempo real.

Vamos desmistificar Closures e `nonlocal` passo a passo, do mais simples ao mais avançado, com exemplos práticos e respostas para todas as suas dúvidas.

## Sumário

1.  [Introdução: O que vamos aprender?](#1-introdução-o-que-vamos-aprender)
2.  [Nível Orango-tango: O Básico do Básico](#2-nível-orango-tango-o-básico-do-básico)
    *   [Funções Aninhadas](#funções-aninhadas)
    *   [Escopo de Variáveis (LEGB)](#escopo-de-variáveis-legb)
3.  [Nível Iniciante: Entendendo Closures](#3-nível-iniciante-entendendo-closures)
    *   [O que é uma Closure?](#o-que-é-uma-closure)
    *   [Exemplo Simples de Closure](#exemplo-simples-de-closure)
    *   [Quando usar Closures?](#quando-usar-closures)
4.  [Nível Intermediário: A Magia do `nonlocal`](#4-nível-intermediário-a-magia-do-nonlocal)
    *   [O Problema: Modificando Variáveis em Closures](#o-problema-modificando-variáveis-em-closures)
    *   [A Solução: `nonlocal`](#a-solução-nonlocal)
    *   [`nonlocal` vs. `global`](#nonlocal-vs-global)
5.  [Nível Avançado: Casos de Uso e Detalhes](#5-nível-avançado-casos-de-uso-e-detalhes)
    *   [Closures com Decoradores](#closures-com-decoradores)
    [Closures e Programação Funcional](#closures-e-programação-funcional)
    *   [Performance e Considerações](#performance-e-considerações)
6.  [Perguntas Frequentes (FAQ)](#6-perguntas-frequentes-faq)
    *   [Toda função aninhada é uma closure?](#toda-função-aninhada-é-uma-closure)
    *   [Qual a diferença entre `nonlocal` e `global`?](#qual-a-diferença-entre-nonlocal-e-global)
    *   [Closures causam vazamento de memória?](#closures-causam-vazamento-de-memória)
    *   [Posso usar `nonlocal` em classes?](#posso-usar-nonlocal-em-classes)
7.  [Armadilhas Comuns e Como Evitá-las](#7-armadilhas-comuns-e-como-evitá-las)
    *   [Loop Variável](#loop-variável)
    *   [Confusão de Escopo](#confusão-de-escopo)
8.  [Conclusão](#8-conclusão)
9.  [Referências](#9-referências)

---

## 1. Introdução: O que vamos aprender?

Em Python, funções são cidadãos de primeira classe, o que significa que podem ser passadas como argumentos, retornadas de outras funções e atribuídas a variáveis. Essa flexibilidade abre portas para conceitos poderosos como **Closures** e a palavra-chave **`nonlocal`**. Embora possam parecer complexos à primeira vista, eles são ferramentas essenciais para escrever código mais elegante, modular e funcional.

Neste guia, vamos explorar:

*   **Closures:** O que são, como funcionam e por que são úteis.
*   **`nonlocal`:** Como usar essa palavra-chave para modificar variáveis em escopos não-locais, mas também não-globais.

Vamos começar do zero, garantindo que cada conceito seja compreendido antes de avançarmos.

## 2. Nível Orango-tango: O Básico do Básico

Antes de mergulharmos em Closures e `nonlocal`, precisamos entender dois conceitos fundamentais: **funções aninhadas** e **escopo de variáveis**.

### Funções Aninhadas

Em Python, você pode definir uma função dentro de outra função. A função interna é chamada de **função aninhada**.

```python
def funcao_externa():
    mensagem = "Olá do lado de fora!"

    def funcao_interna():
        print(mensagem)

    funcao_interna() # Chamando a função interna

funcao_externa()
# Saída: Olá do lado de fora!
```

Neste exemplo, `funcao_interna` está definida dentro de `funcao_externa`. Ela pode acessar a variável `mensagem` da `funcao_externa`.

### Escopo de Variáveis (LEGB) - Onde Python Procura?

Python tem regras muito claras sobre onde ele procura por uma variável. Imagine que sua casa tem vários cômodos, e você está procurando um objeto. Você não sai correndo para a rua antes de olhar na sua gaveta, certo? Python faz o mesmo, seguindo a ordem **LEGB**:

*   **L**ocal: Onde você está agora (dentro da função atual).
*   **E**nclosing (Não-local): O cômodo ao lado (dentro de funções externas que envolvem a função atual).
*   **G**lobal: A casa inteira (no nível superior do módulo, acessível de qualquer lugar do arquivo).
*   **B**uilt-in: O que já vem com a casa (nomes pré-definidos em Python, como `print`, `len`).

Python procura nesta ordem: **L**ocal -> **E**nclosing -> **G**lobal -> **B**uilt-in. Se encontrar, ele para. Se não encontrar, levanta um `NameError`.

**Visualizando o Escopo LEGB (Diagrama ASCII):**

```
+-----------------------------------------------------------------------+
| Built-in Scope (B)                                                    |
|   (print, len, etc.)                                                  |
|   +-----------------------------------------------------------------+
|   | Global Scope (G)                                                |
|   |   (Variáveis definidas no nível do módulo)                      |
|   |   x = "global"                                                  |
|   |   +-----------------------------------------------------------+
|   |   | Enclosing Scope (E)                                       |
|   |   |   (Função Externa: `funcao_externa`)                      |
|   |   |   x = "enclosing"                                         |
|   |   |   +-----------------------------------------------------+
|   |   |   | Local Scope (L)                                     |
|   |   |   |   (Função Interna: `funcao_interna`)                |
|   |   |   |   x = "local"                                       |
|   |   |   |   print(x)  <-- Procura aqui primeiro!              |
|   |   |   |                                                     |
|   |   |   +-----------------------------------------------------+
|   |   |                                                         |
|   |   |   print(x)  <-- Procura aqui depois!                    |
|   |   |                                                         |
|   |   +-----------------------------------------------------------+
|   |                                                                 |
|   |   print(x)  <-- Procura aqui por último!                        |
|   |                                                                 |
|   +-----------------------------------------------------------------+
+-----------------------------------------------------------------------+
```

**Exemplo Prático de Escopo:**

```python
x = "global"

def funcao_externa():
    x = "enclosing"

    def funcao_interna():
        x = "local"
        print(f"Dentro da funcao_interna (Local): {x}")

    funcao_interna()
    print(f"Dentro da funcao_externa (Enclosing): {x}")

funcao_externa()
print(f"Fora de tudo (Global): {x}")

# Saída:
# Dentro da funcao_interna (Local): local
# Dentro da funcao_externa (Enclosing): enclosing
# Fora de tudo (Global): global
```

Este exemplo demonstra como Python resolve o nome `x` em cada escopo, seguindo a ordem LEGB.

## 3. Nível Iniciante: Entendendo Closures

Agora que entendemos funções aninhadas e escopo, estamos prontos para as Closures.

### O que é uma Closure? (O Cofre Mágico)

Imagine que você tem um **Cofre Mágico**. Você coloca algo dentro dele (uma variável), fecha o cofre e entrega a chave para alguém. Mesmo que você vá embora e nunca mais veja o cofre, a pessoa com a chave ainda pode abrir e ver o que está lá dentro. Ela não pode *mudar* o que está lá dentro sem uma permissão especial, mas pode *acessar*.

Uma **Closure** (ou Fechamento) em Python é exatamente isso: uma função aninhada (interna) que atua como a 'chave' para um 'Cofre Mágico'. Ela **lembra e acessa** variáveis de seu escopo envolvente (a função externa), mesmo depois que a função externa já terminou sua execução.

Em outras palavras, uma closure é uma função que **se lembra do ambiente em que foi criada**.

**Três condições para uma Closure:**
1.  Deve haver uma função aninhada.
2.  A função aninhada deve referenciar uma variável de seu escopo envolvente (a função externa).
3.  A função externa deve retornar a função aninhada.

**Visualizando a Closure (Diagrama ASCII):**

```
+-----------------------+
| funcao_externa()      |
|   variavel_externa = X|
|                       |
|   +-----------------+
|   | funcao_interna()|
|   |   (acessa       |
|   |    variavel_externa)|
|   +-----------------+
|                       |
|   return funcao_interna
+-----------------------+
        |
        | (funcao_externa termina, mas o 'cofre' fica)
        V
+-----------------------+
| Closure (funcao_interna)|
|   (ainda se lembra de |
|    variavel_externa = X)|
+-----------------------+
```
.

### Exemplo Simples de Closure

Vamos ver um exemplo prático que ilustra essas três condições:

```python
def criar_saudacao(saudacao):
    # 'saudacao' é uma variável do escopo envolvente
    def saudar(nome):
        return f"{saudacao}, {nome}!"
    return saudar # Retorna a função aninhada

# 'bom_dia' é agora uma closure
bom_dia = criar_saudacao("Bom dia")

# 'boa_noite' é outra closure
boa_noite = criar_saudacao("Boa noite")

print(bom_dia("Alice"))
# Saída: Bom dia, Alice!

print(boa_noite("Bob"))
# Saída: Boa noite, Bob!

print(bom_dia("Charlie"))
# Saída: Bom dia, Charlie!
```

Neste exemplo:

*   `criar_saudacao` é a função externa.
*   `saudar` é a função aninhada.
*   `saudar` referencia a variável `saudacao` da `criar_saudacao`.
*   `criar_saudacao` retorna `saudar`.

Mesmo depois que `criar_saudacao("Bom dia")` termina sua execução, a função `bom_dia` (que é `saudar`) ainda se lembra do valor de `saudacao` ("Bom dia"). Isso é uma closure!

### Quando usar Closures?

Closures são úteis em várias situações:

*   **Memorização/Cache:** Para armazenar resultados de funções caras.
*   **Decoradores:** São a base de como os decoradores em Python funcionam.
*   **Callbacks:** Quando você precisa de uma função que se lembre de um estado específico.
*   **Funções de Fábrica:** Para criar funções personalizadas com base em parâmetros.
*   **Simulação de Objetos com Estado:** Quando você precisa de um comportamento semelhante a um objeto, mas com uma sintaxe mais funcional.

## 4. Nível Intermediário: A Magia do `nonlocal`

Até agora, vimos que uma closure pode *acessar* variáveis de seu escopo envolvente. Mas e se quisermos *modificar* essas variáveis?

### O Problema: Modificando Variáveis em Closures (O Cofre Mágico Bloqueado)

Voltando à nossa analogia do Cofre Mágico, a chave (a closure) permite que você *veja* o que está dentro do cofre (a variável `saudacao`). Mas e se você quiser *mudar* o conteúdo do cofre? Por padrão, o Cofre Mágico só permite a leitura. Se você tentar colocar algo novo, ele assume que você está criando um *novo* cofre ao seu lado, não modificando o original.

Considere o seguinte exemplo de um contador, onde tentamos modificar uma variável do escopo envolvente:

```python
def criar_contador():
    contador = 0 # Variável no escopo envolvente

    def incrementar():
        # Se tentarmos fazer contador = contador + 1 aqui, Python assume que
        # estamos criando uma *nova* variável 'contador' no escopo LOCAL de 'incrementar'.
        # Se tentarmos ler 'contador' antes de atribuir, teríamos um UnboundLocalError.
        print(f"Valor atual (interno): {contador}") # Isso funciona, pois é apenas leitura
        # contador = contador + 1 # ISSO CAUSARIA UM ERRO: UnboundLocalError

    return incrementar

meu_contador = criar_contador()
meu_contador()
# Saída: Valor atual (interno): 0
# Se descomentássemos 'contador = contador + 1', teríamos um UnboundLocalError.
# O Python não sabe que queremos modificar o 'contador' de fora.
```

O problema é que, por padrão, quando você faz uma atribuição (`=`) a uma variável dentro de uma função, Python assume que você está criando uma nova variável no escopo **local** dessa função. Ele não procura nos escopos externos para atribuição, a menos que seja explicitamente instruído.

### A Solução: `nonlocal` (O Contrato de Acesso Especial)

A palavra-chave `nonlocal` é como um **Contrato de Acesso Especial** para o nosso Cofre Mágico. Ela diz ao Python: "Ei, esta variável que estou prestes a modificar não é minha (local), nem é de todo mundo (global). Ela pertence a um dos Cofres Mágicos que me envolvem. Vá lá e modifique *aquele* cofre!".

`nonlocal` foi introduzida no Python 3 para resolver exatamente esse problema. Ela permite que você declare que uma variável dentro de uma função aninhada não é local a essa função, mas sim pertence ao escopo **envolvente mais próximo** (não global).

Vamos corrigir o contador com `nonlocal`:

```python
def criar_contador():
    contador = 0 # Variável no escopo envolvente

    def incrementar():
        nonlocal contador # <--- O Contrato de Acesso Especial!
        contador += 1
        return contador

    return incrementar

meu_contador = criar_contador()
print(meu_contador()) # Saída: 1
print(meu_contador()) # Saída: 2
print(meu_contador()) # Saída: 3

outro_contador = criar_contador()
print(outro_contador()) # Saída: 1 (cada closure tem seu próprio estado, seu próprio cofre!)
```

Agora, quando `incrementar()` é chamada, `nonlocal contador` informa ao Python para modificar a variável `contador` que pertence à `criar_contador`, e não criar uma nova variável local.

**Visualizando o `nonlocal` (Diagrama ASCII):**

```
+-----------------------+
| funcao_externa()      |
|   contador = 0        |
|                       |
|   +-----------------+
|   | funcao_interna()|
|   |   nonlocal contador |
|   |   contador += 1 |
|   +-----------------+
|                       |
|   return funcao_interna
+-----------------------+
        |
        | (funcao_externa termina, mas o estado é mantido)
        V
+-----------------------+
| Closure (funcao_interna)|
|   (com acesso de escrita |
|    ao contador = 0 -> 1 -> 2)|
+-----------------------+
```


### `nonlocal` vs. `global` (A Tabela de Decisão Definitiva)

É crucial entender a diferença entre `nonlocal` e `global`. Pense nisso como diferentes tipos de "permissões" para acessar e modificar variáveis em diferentes "níveis" da sua casa (seu código).

*   **`global`**: É como dizer "Estou falando da variável que está na **rua** (escopo global do módulo). Posso criar uma nova lá ou mudar uma que já existe."
*   **`nonlocal`**: É como dizer "Estou falando da variável que está na **sala** (escopo envolvente), mas não é a que está no meu bolso (escopo local). Eu só posso mudar uma que já existe na sala."

**Exemplo de `global`:**

```python
variavel_global = 10

def modificar_global():
    global variavel_global # Declara que estamos falando da variável na "rua"
    variavel_global += 1
    print(f"Dentro da função (global): {variavel_global}")

modificar_global()
# Saída: Dentro da função (global): 11
print(f"Fora da função (global): {variavel_global}")
# Saída: Fora da função (global): 11
```

**Tabela de Decisão Definitiva: Qual palavra-chave usar?**

| Cenário                                       | Ação Desejada      | Palavra-chave a Usar | Observações                                                                                                                                                                    |
| :-------------------------------------------- | :----------------- | :------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Dentro da função atual**                    | Ler                | Nenhuma              | Comportamento padrão. Python procura no escopo local primeiro.                                                                                                                  |
| **Dentro da função atual**                    | Criar/Modificar    | Nenhuma              | Comportamento padrão. Cria ou modifica uma variável local.                                                                                                                     |
| **Variável em função externa (envolvente)**   | Ler                | Nenhuma              | Comportamento padrão. Python procura no escopo envolvente se não encontrar localmente.                                                                                         |
| **Variável em função externa (envolvente)**   | Modificar          | `nonlocal`           | **Obrigatório** para modificar uma variável que não é local nem global, mas está em um escopo envolvente. A variável *deve* existir nesse escopo.                               |
| **Variável no nível superior do módulo**      | Ler                | Nenhuma              | Comportamento padrão. Python procura no escopo global se não encontrar localmente ou em escopos envolventes.                                                                    |
| **Variável no nível superior do módulo**      | Criar/Modificar    | `global`             | **Obrigatório** para criar ou modificar uma variável no escopo global. Se não existir, será criada.                                                                            |

## 5. Nível Avançado: Casos de Uso e Detalhes

Closures e `nonlocal` são a espinha dorsal de muitos padrões de design em Python.

### Closures com Decoradores

Decoradores são funções que recebem uma função como argumento, adicionam alguma funcionalidade e retornam uma nova função (geralmente uma closure). Eles são um dos usos mais comuns e poderosos de closures.

```python
def meu_decorador(func):
    def wrapper(*args, **kwargs):
        print("Antes da função ser chamada.")
        resultado = func(*args, **kwargs)
        print("Depois da função ser chamada.")
        return resultado
    return wrapper

@meu_decorador
def saudar(nome):
    print(f"Olá, {nome}!")

saudar("Mundo")
# Saída:
# Antes da função ser chamada.
# Olá, Mundo!
# Depois da função ser chamada.
```

Neste caso, `wrapper` é uma closure que se lembra da função `func` (a função decorada) e a executa, adicionando comportamento antes e depois.

### Closures e Programação Funcional

Closures são fundamentais para a programação funcional, permitindo a criação de funções de ordem superior (funções que operam em outras funções) e a manutenção de estado de forma encapsulada.

**Exemplo: Currying/Aplicação Parcial**

```python
def multiplicar(x):
    def por(y):
        return x * y
    return por

dobrar = multiplicar(2)
triplicar = multiplicar(3)

print(dobrar(5))   # Saída: 10
print(triplicar(5)) # Saída: 15
```

Aqui, `dobrar` e `triplicar` são closures que 
se lembram do valor de `x` (2 e 3, respectivamente) do seu escopo envolvente.

### Performance e Considerações

*   **Overhead:** Closures introduzem um pequeno overhead de performance devido à forma como o Python gerencia os escopos. No entanto, para a maioria das aplicações, isso é insignificante e o benefício da clareza e modularidade do código supera o custo.
*   **Legibilidade:** Usadas corretamente, closures podem tornar o código mais legível e conciso. Usadas em excesso ou de forma confusa, podem dificultar a compreensão.
*   **Vazamento de Memória:** Closures mantêm referências a variáveis de seu escopo envolvente. Se essas variáveis forem grandes objetos e a closure for mantida por muito tempo, isso pode levar a um consumo de memória maior do que o esperado. É importante estar ciente disso em cenários de longa duração.

## 6. Sob o Capô (Under the Hood): Como Python Lida com Isso

Para entender realmente Closures e `nonlocal`, é útil dar uma olhada em como o Python os implementa internamente.

### Objetos `cell` e `__closure__`

Quando uma closure é criada, o Python não copia os valores das variáveis do escopo envolvente. Em vez disso, ele cria um objeto especial chamado `cell` para cada variável que a closure precisa acessar. A closure então armazena referências a esses objetos `cell`.

Você pode inspecionar isso usando o atributo `__closure__` de uma função:

```python
def criar_saudacao(saudacao):
    def saudar(nome):
        return f"{saudacao}, {nome}!"
    return saudar

bom_dia = criar_saudacao("Bom dia")

print(bom_dia.__closure__) # Saída: (<cell at 0x...: str object at 0x...>,)
print(bom_dia.__closure__[0].cell_contents) # Saída: Bom dia
```

Cada item na tupla `__closure__` é um objeto `cell`. O atributo `cell_contents` de um objeto `cell` revela o valor da variável que ele está encapsulando.

### Como `nonlocal` Interage com `cell`

Quando você usa `nonlocal`, você está dizendo ao Python para que, em vez de criar uma nova variável local ou procurar uma global, ele modifique o `cell_contents` do objeto `cell` correspondente no escopo envolvente. Isso permite que a função interna altere o estado da variável na função externa.

```python
def criar_contador():
    contador = 0

    def incrementar():
        nonlocal contador
        contador += 1
        return contador

    return incrementar

meu_contador = criar_contador()
meu_contador()

# O objeto cell de 'contador' é o que está sendo modificado
# (Acessar diretamente __closure__ para modificação não é recomendado em código de produção)
# print(meu_contador.__closure__[0].cell_contents) # Seria 1 após a primeira chamada
```

## 7. Perguntas Frequentes (FAQ)

### Toda função aninhada é uma closure?

Não. Uma função aninhada só se torna uma closure se ela **referenciar variáveis de seu escopo envolvente** e a **função externa retornar a função aninhada**. Se a função aninhada não referencia nenhuma variável externa ou não é retornada, ela é apenas uma função aninhada comum.

### Qual a diferença entre `nonlocal` e `global`?

*   **`global`**: Refere-se a variáveis no escopo do módulo (nível superior do arquivo). Permite criar ou modificar variáveis globais.
*   **`nonlocal`**: Refere-se a variáveis em um escopo envolvente (não local, não global). Permite modificar variáveis de uma função externa que envolve a função atual.

Lembre-se: `nonlocal` exige que a variável já exista em um escopo envolvente. `global` pode criar a variável se ela não existir.

### Closures causam vazamento de memória?

Podem, se não forem usadas com cuidado. Uma closure mantém uma referência ao ambiente em que foi criada. Se esse ambiente contém objetos grandes e a closure é armazenada por um longo período (por exemplo, em uma lista global), esses objetos não serão coletados pelo coletor de lixo, levando a um aumento no uso de memória. Na maioria dos casos de uso típicos, isso não é um problema significativo.

### Posso usar `nonlocal` em classes?

Não diretamente. `nonlocal` é para escopos de função aninhada. Em classes, você lida com atributos de instância (`self.variavel`) ou atributos de classe (`NomeDaClasse.variavel`). O conceito de 
escopo em classes é diferente, e `nonlocal` não se aplica a atributos de classe ou instância.

## 8. Desafios Práticos (Teste seu Conhecimento!)

Para realmente dominar Closures e `nonlocal`, a prática é essencial. Tente resolver os desafios abaixo. As soluções estão ocultas – clique para revelar!

### Desafio 1: Criador de Saudações Personalizadas

Crie uma função `gerador_saudacao(idioma)` que retorna uma closure. Essa closure deve receber um `nome` e retornar uma saudação no `idioma` especificado. Exemplo: `saudar_ingles = gerador_saudacao("inglês")`, `saudar_ingles("Alice")` deve retornar "Hello, Alice!".

<details>
<summary>Clique para ver a solução</summary>

```python
def gerador_saudacao(idioma):
    def saudar(nome):
        if idioma == "português":
            return f"Olá, {nome}!"
        elif idioma == "inglês":
            return f"Hello, {nome}!"
        else:
            return f"Saudação desconhecida para {nome} em {idioma}."
    return saudar

saudar_portugues = gerador_saudacao("português")
saudar_ingles = gerador_saudacao("inglês")

print(saudar_portugues("Maria"))
print(saudar_ingles("John"))
```

</details>

### Desafio 2: Contador com Reset

Crie uma função `criar_contador_com_reset()` que retorna duas closures: `incrementar` e `resetar`. A função `incrementar` deve aumentar o contador em 1 e retorná-lo. A função `resetar` deve zerar o contador. Ambas devem operar sobre a mesma variável `contador` do escopo envolvente.

<details>
<summary>Clique para ver a solução</summary>

```python
def criar_contador_com_reset():
    contador = 0

    def incrementar():
        nonlocal contador
        contador += 1
        return contador

    def resetar():
        nonlocal contador
        contador = 0

    return incrementar, resetar

inc, res = criar_contador_com_reset()

print(inc()) # Saída: 1
print(inc()) # Saída: 2
res()
print(inc()) # Saída: 1 (resetou!)
```

</details>

### Desafio 3: Validador de Senha

Crie uma função `gerador_validador_senha(min_len, max_len)` que retorna uma closure `validar_senha`. Esta closure deve receber uma senha e verificar se ela tem um comprimento entre `min_len` e `max_len` (inclusive). Se a senha for válida, retorna `True`, caso contrário, `False`.

<details>
<summary>Clique para ver a solução</summary>

```python
def gerador_validador_senha(min_len, max_len):
    def validar_senha(senha):
        return min_len <= len(senha) <= max_len
    return validar_senha

validador_forte = gerador_validador_senha(8, 16)
validador_medio = gerador_validador_senha(6, 12)

print(f"Senha 'minhasenha123' é forte? {validador_forte('minhasenha123')}") # True
print(f"Senha 'curta' é forte? {validador_forte('curta')}") # False
print(f"Senha 'abcde' é média? {validador_medio('abcde')}") # False
print(f"Senha 'abcdef' é média? {validador_medio('abcdef')}") # True
```

</details>

## 9. Armadilhas Comuns e Como Evitá-las

### Loop Variável

Uma armadilha comum ao usar closures em loops é que a variável do loop é compartilhada entre todas as closures criadas, em vez de cada closure capturar seu próprio valor no momento da criação. Isso acontece porque a closure captura a *referência* à variável, não o seu *valor*.

```python
funcoes = []
for i in range(3):
    def minha_funcao():
        print(i)
    funcoes.append(minha_funcao)

for f in funcoes:
    f()
# Saída esperada: 0, 1, 2
# Saída real: 2, 2, 2
```

**Por que isso acontece?** Quando `minha_funcao` é chamada, ela procura o valor de `i` no escopo envolvente. No momento da execução, o loop `for` já terminou, e `i` tem o valor final de `2`.

**Como evitar:** Use um argumento padrão para a função interna, que é avaliado no momento da definição da função.

```python
funcoes = []
for i in range(3):
    def minha_funcao(valor_i=i): # Captura o valor de i no momento da definição
        print(valor_i)
    funcoes.append(minha_funcao)

for f in funcoes:
    f()
# Saída: 0, 1, 2
```

Outra forma é usar `functools.partial` ou uma `lambda` com argumento padrão.

### Confusão de Escopo

É fácil confundir quando usar `nonlocal` ou `global`. Lembre-se da regra LEGB. Se você está tentando modificar uma variável que não é local à função atual, mas também não é global (ou seja, está em uma função externa que a envolve), use `nonlocal`.

Se você está tentando modificar uma variável no nível superior do módulo, use `global`.

Se você apenas quer *ler* uma variável de um escopo externo, não precisa de `nonlocal` nem `global`.

## 8. Conclusão

Closures e a palavra-chave `nonlocal` são ferramentas poderosas no arsenal de qualquer desenvolvedor Python. Elas permitem a criação de código mais flexível, modular e expressivo, sendo a base para conceitos avançados como decoradores e programação funcional.

Ao entender como o Python gerencia escopos de variáveis e como `nonlocal` permite a modificação de variáveis em escopos não-locais, você ganha um controle mais refinado sobre o fluxo e o estado do seu programa. Pratique com os exemplos e explore como esses conceitos podem simplificar e aprimorar seus próprios projetos.

Lembre-se: o melhor código é aquele que é claro, eficiente e fácil de manter. Closures e `nonlocal`, quando usados com sabedoria, contribuem significativamente para esses objetivos.

## 10. Engenharia Reversa (Sob o Capô): O Bytecode do Python

Para os curiosos que querem ver como o Python realmente implementa Closures e `nonlocal` em um nível mais baixo, vamos dar uma olhada no **bytecode**. O módulo `dis` (disassembler) do Python nos permite inspecionar as instruções de baixo nível que o interpretador executa.

### Closures e `LOAD_DEREF` / `LOAD_CLOSURE`

Quando uma closure é criada, o Python não copia o valor da variável do escopo envolvente. Em vez disso, ele cria uma "célula" (um objeto `cell`) para essa variável. A função interna (a closure) então referencia essa célula. No bytecode, você verá operações como `LOAD_CLOSURE` (para carregar a célula) e `LOAD_DEREF` (para carregar o valor da célula).

Vamos analisar o bytecode da nossa função `criar_saudacao` e da closure `saudar`:

```python
import dis

def criar_saudacao(saudacao):
    def saudar(nome):
        return f"{saudacao}, {nome}!"
    return saudar

print("\n--- Bytecode de criar_saudacao (função externa) ---")
dis.dis(criar_saudacao)

bom_dia = criar_saudacao("Bom dia")

print("\n--- Bytecode de bom_dia (a closure) ---")
dis.dis(bom_dia)
```

**Análise do Bytecode:**

*   **`criar_saudacao`**: Você verá `LOAD_CLOSURE` e `MAKE_FUNCTION`. `LOAD_CLOSURE` prepara a variável `saudacao` para ser capturada. `MAKE_FUNCTION` cria a função `saudar`, anexando as células capturadas.
*   **`bom_dia` (a closure `saudar`)**: Você verá `LOAD_DEREF`. Isso significa que a função está acessando uma variável que não é local, mas está em uma célula (ou seja, foi capturada de um escopo envolvente).

### `nonlocal` e `STORE_DEREF`

Quando usamos `nonlocal`, estamos dizendo ao Python para modificar o valor dentro da célula, em vez de criar uma nova variável local. No bytecode, isso se reflete na instrução `STORE_DEREF`.

Vamos analisar o bytecode da nossa função `criar_contador_correto` e da closure `incrementar`:

```python
import dis

def criar_contador_correto():
    contador = 0
    def incrementar():
        nonlocal contador
        contador += 1
        return contador
    return incrementar

print("\n--- Bytecode de criar_contador_correto (função externa) ---")
dis.dis(criar_contador_correto)

meu_contador = criar_contador_correto()

print("\n--- Bytecode de meu_contador (a closure) ---")
dis.dis(meu_contador)
```

**Análise do Bytecode:**

*   **`criar_contador_correto`**: Similarmente, `LOAD_CLOSURE` e `MAKE_FUNCTION` para preparar `contador`.
*   **`meu_contador` (a closure `incrementar`)**: Você verá `LOAD_DEREF` (para ler o valor atual da célula `contador`), `INPLACE_ADD` (para somar 1) e `STORE_DEREF` (para armazenar o novo valor de volta na célula `contador`). `STORE_DEREF` é a chave aqui, indicando que uma variável não-local está sendo modificada.

### O Laboratório de Código Interativo (`playground.py`)

Para explorar esses conceitos em tempo real, execute o arquivo `playground.py` que acompanha este guia. Ele contém todos os exemplos discutidos, incluindo a inspeção de bytecode, e permite que você experimente e veja as saídas diretamente no seu terminal.

```bash
python playground.py
```

## 11. Referências

[1] [Python Documentation: Closures](https://docs.python.org/3/reference/expressions.html#closures)
[2] [Python Documentation: The nonlocal statement](https://docs.python.org/3/reference/simple_stmts.html#the-nonlocal-statement)
[3] [Python Documentation: The global statement](https://docs.python.org/3/reference/simple_stmts.html#the-global-statement)
[4] [Real Python: Closures in Python](https://realpython.com/inner-functions-nested-functions-python/)
[5] [GeeksforGeeks: nonlocal keyword in Python](https://www.geeksforgeeks.org/nonlocal-keyword-python/)
