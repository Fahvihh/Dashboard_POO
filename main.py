import matplotlib.pyplot as plt
import pandas as pd

# CONFIGURAÇÃO GLOBAL DE ESTILO
plt.style.use('seaborn-v0_8')   # estilo bonito e moderno
plt.rcParams['font.family'] = 'Arial'   # fonte
plt.rcParams['font.size'] = 12          # tamanho padrão
plt.rcParams['axes.facecolor'] = '#f9f9f9'  # fundo dos eixos
plt.rcParams['figure.facecolor'] = '#ffffff'  # fundo da figura
plt.rcParams['axes.edgecolor'] = '#333333'   # cor da borda dos eixos

class Aluno:
    def __init__(self, ra, nome_aluno, semestre, estilo, frequencia, nota1, nota2, media):
        self.__ra = ra
        self.nome = nome_aluno
        self.semestre = semestre
        self.estilo = estilo
        self.frequencia = frequencia
        self.nota1 = nota1
        self.nota2 = nota2
        self.media = media

    def aprovado(self):
        return self.media >= 7.5

    @property
    def ra(self):
        return self.__ra

class Dashboard:
    def __init__(self, todosAlunos):
        self.todosAlunos = todosAlunos
        self.df = self._criar_dataframe()

    def _criar_dataframe(self):
        dados = []
        for aluno in self.todosAlunos:
            dados.append({
                "RA": aluno.ra,
                "NOME": aluno.nome,
                "SEMESTRE": aluno.semestre,
                "ESTILO DE APRENDER": aluno.estilo,
                "FREQUÊNCIA": aluno.frequencia,
                "NOTA 1": aluno.nota1,
                "NOTA 2": aluno.nota2,
                "MÉDIA": aluno.media,
                "APROVADO": aluno.aprovado()
            })
        return pd.DataFrame(dados)

    def Graficos(self):
        fig, axs = plt.subplots(1, 3, figsize=(12, 4))
        plt.tight_layout(w_pad=3)

        # GRÁFICO I - Média por semestre
        media_semestre = self.df.groupby("SEMESTRE")["MÉDIA"].mean()
        axs[0].bar(media_semestre.index, media_semestre.values, color='#317A86', edgecolor='black', linewidth=1)
        axs[0].set_ylabel('MÉDIA', fontsize=12)
        axs[0].set_title('GRÁFICO I - MÉDIA POR SEMESTRE', fontsize=14, weight='bold', color='#333')
        axs[0].set_facecolor('#f9f9f9')
        axs[0].set_ylim(2, 10)

        # GRÁFICO II - Aprovados x Reprovados
        aprovados = sum(aluno.aprovado() for aluno in lista_alunos)
        reprovados = len(self.df) - aprovados
        axs[1].pie(
            [aprovados, reprovados],
            labels=['APROVADO', 'REPROVADO'],
            autopct='%1.1f%%',
            startangle=20,
            textprops={'fontsize': 12, 'color': 'white'},
            colors = ['#5D8679', '#61727C'],
            wedgeprops = {'edgecolor': 'black', 'linewidth': 1}
        )
        axs[1].set_title('GRÁFICO II - Aprovados x Reprovados', fontsize=14, weight='bold', color='#333')

        # GRÁFICO III - Estilo de aprendizagem
        estilos = self.df["ESTILO DE APRENDER"].value_counts()
        axs[2].plot(estilos.index, estilos.values, marker='o', color='#3E7C59', linewidth=1)
        axs[2].set_title("ESTILOS DE APRENDIZAGEM", fontsize=14, weight='bold', color='#333')
        axs[2].set_ylabel("Quantidade", fontsize=12)
        axs[2].set_xticklabels(estilos.index, rotation=15)

        plt.tight_layout()
        plt.show()


# Lendo o Excel com a tabela alunos
df = pd.read_excel("dados/alunos_dashboard.xlsx")

# Criando Lista de Objetos e linkando os objetos com a planilha do excel
lista_alunos = []
for index, row in df.iterrows():
    aluno = Aluno(
        ra = row['RA'],
        nome_aluno = row['Nome'],
        semestre = row['Semestre'],
        estilo = row['Estilo'],
        frequencia = row['Frequencia'],
        nota1 = row['Nota1'],
        nota2 = row['Nota2'],
        media = row['Media']
    )
    lista_alunos.append(aluno)

dashboard = Dashboard(lista_alunos)
dashboard.Graficos()