
🖥️ Dashboard de Alunos - Python (Pandas & Matplotlib)

⸻

📌 Sobre o Projeto

Este é um dashboard de alunos desenvolvido em Python usando Programação Orientada a Objetos (POO), com foco em:
- Criar classes e objetos para organizar o código 
- Integrar objetos com dados reais de uma planilha Excel
- Explorar visualização de dados com Pandas e Matplotlib
- Criar gráficos com estilo visual agradável, usando cores, bordas e fontes legíveis

Este projeto foi desenvolvido como experiência de aprendizado durante uma semana, começando meus estudos em POO e em bibliotecas essenciais para análise de dados.

⸻

🗂 Estrutura do Banco de Dados

O banco de dados utilizado é uma planilha Excel (alunos_dashboard.xlsx) com os seguintes campos:
- RA: Registro Acadêmico do aluno, que identifica cada estudante de forma única.
- Nome: Nome completo do aluno.
- Semestre: Semestre atual em que o aluno está matriculado.
- Estilo: Estilo de aprendizagem do aluno, que pode ser:
  - Leitura/Escrita
  - Auditivo
  - Visual
  - Cinestésico
- Frequência: Presença do aluno nas aulas.
- Nota 1 / Nota 2: Notas obtidas nas avaliações.
- Média: Média final calculada a partir das notas.

⚡ No DataFrame do Python, foi criada também a coluna Aprovado, indicando se a média é ≥7.5. Esta coluna não existe na planilha original, sendo uma adaptação que permite gerar gráficos de aprovação automaticamente.

⸻

📊 Gráficos Gerados

O dashboard exibe três tipos de gráficos diferentes:
 1. 📈 Gráfico de barras vertical: Média por semestre
 2. 🥧 Gráfico de pizza: Percentual de alunos aprovados x reprovados, com cores personalizadas, bordas pretas e porcentagens em branco
 3. 📉 Gráfico de linha: Distribuição dos estilos de aprendizagem, com marcadores para destacar cada ponto

Todos os gráficos possuem cores consistentes, bordas e espaçamento adequado, proporcionando uma apresentação limpa e profissional.

⸻

⚙️ Tecnologias Utilizadas
 • Python 3 🐍
 • Pandas 📊
 • Matplotlib 📉

Bibliotecas amplamente utilizadas no mercado para análise de dados e visualização.

⸻

🧩 Estrutura do Código

Classe Aluno
 • Representa cada aluno com atributos como RA, nome, semestre, estilo de aprendizagem, frequência, notas e média
 • Método aprovado() retorna True ou False dependendo da média

Classe Dashboard
 • Cria um DataFrame a partir da lista de objetos Aluno
 • Gera os gráficos do dashboard
 • Agrupa dados, calcula médias, conta aprovados/reprovados e estilos de aprendizagem
 • Aplica estilos visuais consistentes em todos os gráficos

⸻

💡 Aprendizados
 • POO: organização do código, classes, métodos e encapsulamento
 • Integração com dados reais: leitura de Excel e manipulação de DataFrame
 • Visualização de dados: cores, bordas, fontes e layout
 • Exploração de Pandas e Matplotlib, bibliotecas essenciais em muitas empresas

Este projeto demonstra meu interesse em aprendizado contínuo e prática de habilidades importantes para análise de dados e desenvolvimento em Python.

⸻

🏁 Como Executar
1. Instale Python 3 e bibliotecas necessárias:

       pip install pandas matplotlib openpyxl

2. certifique-se que o arquivo alunos_dashboard.xlsx esta na pasta dados/ 
3. Execute o script Python:

        python main.py

 4. Os gráficos serão exibidos automaticamente

💡 Dica: Para salvar os gráficos em alta resolução:

    plt.savefig("dashboard.png", dpi=300, bbox_inches='tight')


⸻

📷 Exemplo Visual

![img.png](dados/img.png)
⸻

🚀 Próximos Passos
- Explorar mais tipos de gráficos e análises
- Aprimorar a interatividade do dashboard
- Melhorar visualmente e cores
- Continuar estudando Pandas, Matplotlib e POO para projetos mais avançados

⸻

✨ Observações
- Este projeto é uma experiência de aprendizado.
- O foco principal foi entender POO, manipulação de dados e visualização.
- O estilo visual foi pensado para deixar os gráficos agradáveis e legíveis, mesmo sendo um projeto inicial.

⸻

Obrigada por visitar este projeto! Se tiver alguma sugestão, crítica ou dica, ficarei feliz em receber!
