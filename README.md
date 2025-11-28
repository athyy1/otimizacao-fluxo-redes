# Otimização de Fluxo em Redes - UNIVASF

**Universidade Federal do Vale do São Francisco (UNIVASF)**  
*Colegiado de Engenharia de Computação*

Este projeto foi desenvolvido como parte da disciplina de **Álgebra Linear**, abordando um problema complexo de otimização de fluxo em redes hidráulicas. Utilizamos técnicas avançadas de **Programação Linear** e **Mínimos Quadrados** para modelar e resolver o sistema.

## Descrição do Problema

O objetivo é determinar as vazões ótimas em uma rede de tubulações para minimizar o fluxo total bombeado, garantindo a eficiência do sistema e respeitando rigorosamente as restrições de conservação de massa nos nós e as capacidades máximas das bombas e tubulações.

## Estrutura do Repositório

- `src/`: Contém os scripts Python com as soluções.
    - `otimizacao_linear.py`: Solução final utilizando `scipy.optimize.linprog`. Considera tubos com capacidade de 30 L/s.
    - `minimos_quadrados.py`: Abordagem inicial utilizando o método dos Mínimos Quadrados (`numpy.linalg.lstsq`).
- `docs/`: Contém a documentação do projeto.
    - `Relatório - Fluxo em Redes.pdf`: Relatório detalhado do projeto.

## Pré-requisitos

Certifique-se de ter o Python instalado. As dependências do projeto estão listadas em `requirements.txt`.

Para instalar as dependências, execute:

```bash
pip install -r requirements.txt
```

## Como Executar

Para rodar a solução final (Programação Linear):

```bash
python src/otimizacao_linear.py
```

Para rodar a solução inicial (Mínimos Quadrados):

```bash
python src/minimos_quadrados.py
```
