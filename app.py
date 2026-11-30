
import customtkinter as ctk
from tkinter import messagebox

from logic import (
    adicionar_estudante,
    listar_estudantes,
    adicionar_unidade_curricular,
    listar_unidades_curriculares,
    registar_classificacao,
    calcular_media,
    listar_classificacoes)

# ==========================================
# CONFIGURACAO
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Sistema de Gestão Académica")
app.geometry("1100x700")
app.minsize(950, 600)

COR_FUNDO = "#141414"
COR_MENU = "#101010"
COR_CARTAO = "#1E1E1E"
COR_AZUL = "#2563EB"
COR_TEXTO = "#FFFFFF"
COR_SECUNDARIO = "#A0A0A0"


# ==========================================
# ESTRUTURA PRINCIPAL
# ==========================================

menu = ctk.CTkFrame(app, width=220, corner_radius=0, fg_color=COR_MENU)
menu.pack(side="left", fill="y")
menu.pack_propagate(False)

conteudo = ctk.CTkFrame(app, corner_radius=0, fg_color=COR_FUNDO)
conteudo.pack(side="right", fill="both", expand=True)


# ==========================================
# MENU LATERAL
# ==========================================

ctk.CTkLabel(
    menu,
    text="SISTEMA\nACADÉMICO",
    font=("Arial", 22, "bold"),
    text_color=COR_TEXTO
).pack(pady=(35, 40))


# ==========================================
# FUNCOES DE NAVEGACAO
# ==========================================

def limpar_conteudo():
    for widget in conteudo.winfo_children():
        widget.destroy()


def criar_titulo(texto, descricao=None):
    ctk.CTkLabel(
        conteudo,
        text=texto,
        font=("Arial", 28, "bold"),
        text_color=COR_TEXTO
    ).pack(anchor="w", padx=35, pady=(30, 5))

    if descricao:
        ctk.CTkLabel(
            conteudo,
            text=descricao,
            font=("Arial", 14),
            text_color=COR_SECUNDARIO
        ).pack(anchor="w", padx=35, pady=(0, 20))


def criar_botao_menu(texto, funcao):
    ctk.CTkButton(
        menu,
        text=texto,
        height=45,
        corner_radius=8,
        fg_color="transparent",
        hover_color="#252525",
        anchor="w",
        font=("Arial", 15),
        command=funcao
    ).pack(fill="x", padx=15, pady=5)


# ==========================================
# PAGINA INICIAL
# ==========================================

def pagina_inicio():
    limpar_conteudo()

    criar_titulo(
        "Painel Inicial",
        "Visão geral do sistema académico"
    )

    estudantes = listar_estudantes()
    unidades = listar_unidades_curriculares()

    # Cartoes
    cartoes = ctk.CTkFrame(conteudo, fg_color="transparent")
    cartoes.pack(fill="x", padx=35, pady=20)

    cartoes.grid_columnconfigure((0, 1), weight=1)

    def criar_cartao(titulo, valor, coluna):
        cartao = ctk.CTkFrame(
            cartoes,
            fg_color=COR_CARTAO,
            corner_radius=15,
            height=130
        )
        cartao.grid(
            row=0,
            column=coluna,
            padx=10,
            pady=10,
            sticky="nsew"
        )
        cartao.pack_propagate(False)

        ctk.CTkLabel(
            cartao,
            text=titulo,
            font=("Arial", 15),
            text_color=COR_SECUNDARIO
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            cartao,
            text=str(valor),
            font=("Arial", 30, "bold"),
            text_color=COR_TEXTO
        ).pack(anchor="w", padx=20)

    criar_cartao("Estudantes registados", len(estudantes), 0)
    criar_cartao("Unidades curriculares", len(unidades), 1)

    ctk.CTkLabel(
        conteudo,
        text="Acesso rápido",
        font=("Arial", 20, "bold")
    ).pack(anchor="w", padx=45, pady=(30, 15))

    ctk.CTkButton(
        conteudo,
        text="Gestão de estudantes",
        height=45,
        command=pagina_estudantes
    ).pack(anchor="w", padx=45, pady=8)

    ctk.CTkButton(
        conteudo,
        text="Gestão de unidades curriculares",
        height=45,
        command=pagina_uc
    ).pack(anchor="w", padx=45, pady=8)

    ctk.CTkButton(
        conteudo,
        text="Gestão de classificações",
        height=45,
        command=pagina_classificacoes
    ).pack(anchor="w", padx=45, pady=8)


# ==========================================
# PAGINA DE ESTUDANTES
# ==========================================


def pagina_estudantes():
    limpar_conteudo()

    criar_titulo(
        "Estudantes",
        "Gestão e consulta de estudantes registados"
    )

    # Formulário de registo
    formulario = ctk.CTkFrame(
        conteudo,
        fg_color=COR_CARTAO,
        corner_radius=15
    )
    formulario.pack(fill="x", padx=35, pady=10)

    entrada_numero = ctk.CTkEntry(
        formulario,
        placeholder_text="Número do estudante",
        height=40
    )
    entrada_numero.pack(fill="x", padx=20, pady=10)

    entrada_nome = ctk.CTkEntry(
        formulario,
        placeholder_text="Nome completo",
        height=40
    )
    entrada_nome.pack(fill="x", padx=20, pady=10)

    entrada_curso = ctk.CTkEntry(
        formulario,
        placeholder_text="Curso",
        height=40
    )
    entrada_curso.pack(fill="x", padx=20, pady=10)

    # Área dos cartões
    ctk.CTkLabel(
        conteudo,
        text="Estudantes registados",
        font=("Arial", 20, "bold")
    ).pack(anchor="w", padx=35, pady=(20, 10))

    lista_cartoes = ctk.CTkScrollableFrame(
        conteudo,
        fg_color="transparent"
    )
    lista_cartoes.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=10
    )

    def consultar_media(numero):
        media = calcular_media(numero)

        if media is None:
            messagebox.showinfo(
                "Média",
                "Este estudante ainda não tem classificações."
            )
        else:
            messagebox.showinfo(
                "Média do estudante",
                f"Média: {media:.2f} valores"
            )

    def atualizar_lista():
        for widget in lista_cartoes.winfo_children():
            widget.destroy()

        estudantes = listar_estudantes()

        if not estudantes:
            ctk.CTkLabel(
                lista_cartoes,
                text="Ainda não existem estudantes registados.",
                text_color=COR_SECUNDARIO
            ).pack(pady=20)
            return

        for estudante in estudantes:

            numero = estudante[1]
            nome = estudante[2]
            curso = estudante[3]

            cartao = ctk.CTkFrame(
                lista_cartoes,
                fg_color=COR_CARTAO,
                corner_radius=15
            )
            cartao.pack(fill="x", padx=10, pady=8)

            ctk.CTkLabel(
                cartao,
                text=nome,
                font=("Arial", 18, "bold"),
                text_color=COR_TEXTO
            ).pack(anchor="w", padx=20, pady=(15, 5))

            ctk.CTkLabel(
                cartao,
                text=f"Número: {numero}",
                font=("Arial", 13),
                text_color=COR_SECUNDARIO
            ).pack(anchor="w", padx=20, pady=3)

            ctk.CTkLabel(
                cartao,
                text=f"Curso: {curso}",
                font=("Arial", 13),
                text_color=COR_SECUNDARIO
            ).pack(anchor="w", padx=20, pady=3)

            ctk.CTkButton(
                cartao,
                text="Consultar média",
                width=150,
                height=35,
                command=lambda n=numero: consultar_media(n)
            ).pack(anchor="e", padx=20, pady=15)

    def guardar():
        resultado = adicionar_estudante(
            entrada_numero.get(),
            entrada_nome.get(),
            entrada_curso.get()
        )

        messagebox.showinfo("Resultado", resultado)

        if "sucesso" in resultado.lower():
            entrada_numero.delete(0, "end")
            entrada_nome.delete(0, "end")
            entrada_curso.delete(0, "end")
            atualizar_lista()

    ctk.CTkButton(
        formulario,
        text="Adicionar estudante",
        height=40,
        command=guardar
    ).pack(padx=20, pady=15)

    atualizar_lista()


# ==========================================
# PAGINA DE UNIDADES CURRICULARES
# ==========================================


def pagina_uc():
    limpar_conteudo()

    criar_titulo(
        "Unidades Curriculares",
        "Gestão e consulta das unidades curriculares"
    )

    # Formulário de registo
    formulario = ctk.CTkFrame(
        conteudo,
        fg_color=COR_CARTAO,
        corner_radius=15
    )
    formulario.pack(fill="x", padx=35, pady=10)

    entrada_nome = ctk.CTkEntry(
        formulario,
        placeholder_text="Nome da unidade curricular",
        height=40
    )
    entrada_nome.pack(fill="x", padx=20, pady=10)

    entrada_codigo = ctk.CTkEntry(
        formulario,
        placeholder_text="Código da unidade curricular",
        height=40
    )
    entrada_codigo.pack(fill="x", padx=20, pady=10)

    # Área dos cartões
    ctk.CTkLabel(
        conteudo,
        text="Unidades curriculares registadas",
        font=("Arial", 20, "bold")
    ).pack(anchor="w", padx=35, pady=(20, 10))

    lista_cartoes = ctk.CTkScrollableFrame(
        conteudo,
        fg_color="transparent"
    )
    lista_cartoes.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=10
    )

    def atualizar_lista():
        for widget in lista_cartoes.winfo_children():
            widget.destroy()

        unidades = listar_unidades_curriculares()

        if not unidades:
            ctk.CTkLabel(
                lista_cartoes,
                text="Ainda não existem unidades curriculares registadas.",
                text_color=COR_SECUNDARIO
            ).pack(pady=20)
            return

        for unidade in unidades:

            nome = unidade[1]
            codigo = unidade[2]

            cartao = ctk.CTkFrame(
                lista_cartoes,
                fg_color=COR_CARTAO,
                corner_radius=15
            )
            cartao.pack(fill="x", padx=10, pady=8)

            ctk.CTkLabel(
                cartao,
                text=nome,
                font=("Arial", 18, "bold"),
                text_color=COR_TEXTO
            ).pack(anchor="w", padx=20, pady=(15, 5))

            ctk.CTkLabel(
                cartao,
                text=f"Código: {codigo}",
                font=("Arial", 13),
                text_color=COR_SECUNDARIO
            ).pack(anchor="w", padx=20, pady=3)

            ctk.CTkLabel(
                cartao,
                text="Unidade Curricular",
                font=("Arial", 11),
                text_color=COR_AZUL
            ).pack(anchor="w", padx=20, pady=(5, 15))

    def guardar():
        resultado = adicionar_unidade_curricular(
            entrada_nome.get(),
            entrada_codigo.get()
        )

        messagebox.showinfo("Resultado", resultado)

        if "sucesso" in resultado.lower():
            entrada_nome.delete(0, "end")
            entrada_codigo.delete(0, "end")
            atualizar_lista()

    ctk.CTkButton(
        formulario,
        text="Adicionar unidade curricular",
        height=40,
        command=guardar
    ).pack(padx=20, pady=15)

    atualizar_lista()


# ==========================================
# PAGINA DE CLASSIFICACOES
# ==========================================




def pagina_classificacoes():
    limpar_conteudo()

    criar_titulo(
        "Classificações",
        "Registo, consulta e acompanhamento do desempenho académico"
    )

    # Formulário de registo
    formulario = ctk.CTkFrame(
        conteudo,
        fg_color=COR_CARTAO,
        corner_radius=15
    )
    formulario.pack(fill="x", padx=35, pady=10)

    entrada_numero = ctk.CTkEntry(
        formulario,
        placeholder_text="Número do estudante",
        height=40
    )
    entrada_numero.pack(fill="x", padx=20, pady=8)

    entrada_codigo = ctk.CTkEntry(
        formulario,
        placeholder_text="Código da unidade curricular",
        height=40
    )
    entrada_codigo.pack(fill="x", padx=20, pady=8)

    entrada_nota = ctk.CTkEntry(
        formulario,
        placeholder_text="Nota (0 a 20)",
        height=40
    )
    entrada_nota.pack(fill="x", padx=20, pady=8)

    # Título do histórico
    ctk.CTkLabel(
        conteudo,
        text="Histórico de classificações",
        font=("Arial", 20, "bold"),
        text_color=COR_TEXTO
    ).pack(anchor="w", padx=35, pady=(20, 10))

    # Área de pesquisa e filtros
    filtros = ctk.CTkFrame(
        conteudo,
        fg_color=COR_CARTAO,
        corner_radius=12
    )
    filtros.pack(fill="x", padx=35, pady=5)

    entrada_pesquisa = ctk.CTkEntry(
        filtros,
        placeholder_text="Pesquisar estudante ou número...",
        height=38
    )
    entrada_pesquisa.pack(
        side="left",
        fill="x",
        expand=True,
        padx=12,
        pady=12
    )

    unidades = listar_unidades_curriculares()

    opcoes_unidades = ["Todas as unidades"]
    opcoes_unidades += [
        f"{unidade[2]} - {unidade[1]}"
        for unidade in unidades
    ]

    filtro_uc = ctk.CTkOptionMenu(
        filtros,
        values=opcoes_unidades,
        height=38,
        width=210
    )
    filtro_uc.pack(side="left", padx=8, pady=12)

    # Contador
    contador = ctk.CTkLabel(
        conteudo,
        text="Classificações: 0",
        font=("Arial", 13, "bold"),
        text_color=COR_SECUNDARIO
    )
    contador.pack(anchor="w", padx=40, pady=8)

    # Área dos cartões
    lista_cartoes = ctk.CTkScrollableFrame(
        conteudo,
        fg_color="transparent"
    )
    lista_cartoes.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=10
    )

    cores = [
        "#2563EB",
        "#7C3AED",
        "#059669",
        "#D97706",
        "#DB2777",
        "#0891B2"
    ]

    def atualizar_lista(*args):
        for widget in lista_cartoes.winfo_children():
            widget.destroy()

        classificacoes = listar_classificacoes()

        pesquisa = entrada_pesquisa.get().strip().lower()
        unidade_selecionada = filtro_uc.get()

        # Aplicar pesquisa e filtro
        classificacoes_filtradas = []

        for classificacao in classificacoes:
            numero, estudante, codigo, unidade, nota = classificacao

            corresponde_pesquisa = (
                pesquisa in estudante.lower()
                or pesquisa in str(numero)
            )

            corresponde_uc = (
                unidade_selecionada == "Todas as unidades"
                or unidade_selecionada.startswith(codigo + " - ")
            )

            if corresponde_pesquisa and corresponde_uc:
                classificacoes_filtradas.append(classificacao)

        contador.configure(
            text=f"Classificações apresentadas: {len(classificacoes_filtradas)}"
        )

        if not classificacoes_filtradas:
            ctk.CTkLabel(
                lista_cartoes,
                text="Não foram encontradas classificações.",
                text_color=COR_SECUNDARIO
            ).pack(pady=25)
            return

        for indice, classificacao in enumerate(classificacoes_filtradas):

            numero, estudante, codigo, unidade, nota = classificacao
            cor = cores[indice % len(cores)]

            cartao = ctk.CTkFrame(
                lista_cartoes,
                fg_color=COR_CARTAO,
                corner_radius=15,
                border_width=2,
                border_color=cor
            )
            cartao.pack(fill="x", padx=10, pady=8)

            ctk.CTkLabel(
                cartao,
                text=unidade,
                font=("Arial", 18, "bold"),
                text_color=cor
            ).pack(anchor="w", padx=20, pady=(15, 5))

            ctk.CTkLabel(
                cartao,
                text=f"Código: {codigo}",
                text_color=COR_SECUNDARIO
            ).pack(anchor="w", padx=20, pady=3)

            ctk.CTkLabel(
                cartao,
                text=f"Estudante: {estudante} | Nº {numero}",
                text_color=COR_TEXTO
            ).pack(anchor="w", padx=20, pady=3)

            ctk.CTkLabel(
                cartao,
                text=f"Nota: {nota}/20",
                font=("Arial", 20, "bold"),
                text_color="#22C55E" if nota >= 10 else "#EF4444"
            ).pack(anchor="w", padx=20, pady=(5, 15))

    def limpar_filtros():
        entrada_pesquisa.delete(0, "end")
        filtro_uc.set("Todas as unidades")
        atualizar_lista()

    def guardar():
        resultado = registar_classificacao(
            entrada_numero.get(),
            entrada_codigo.get(),
            entrada_nota.get()
        )

        messagebox.showinfo("Resultado", resultado)

        if "sucesso" in resultado.lower():
            entrada_numero.delete(0, "end")
            entrada_codigo.delete(0, "end")
            entrada_nota.delete(0, "end")
            atualizar_lista()

    # Botão de limpar filtros
    ctk.CTkButton(
        filtros,
        text="Limpar",
        width=75,
        height=38,
        fg_color="#444444",
        hover_color="#555555",
        command=limpar_filtros
    ).pack(side="left", padx=8, pady=12)

    # Botão de registo
    ctk.CTkButton(
        formulario,
        text="Registar classificação",
        height=42,
        fg_color=COR_AZUL,
        hover_color="#1D4ED8",
        command=guardar
    ).pack(padx=20, pady=15)

    # Atualização automática dos filtros
    entrada_pesquisa.bind(
        "<KeyRelease>",
        atualizar_lista
    )

    filtro_uc.configure(
        command=atualizar_lista
    )

    atualizar_lista()



# ==========================================
# BOTOES DO MENU
# ==========================================

criar_botao_menu("⌂   Painel Inicial", pagina_inicio)
criar_botao_menu("♙   Estudantes", pagina_estudantes)
criar_botao_menu("▤   Unidades Curriculares", pagina_uc)
criar_botao_menu("▣   Classificações", pagina_classificacoes)

ctk.CTkLabel(
    menu,
    text="Protótipo Funcional\nVersão 0.2",
    font=("Arial", 12),
    text_color=COR_SECUNDARIO
).pack(side="bottom", pady=25)


# ==========================================
# INICIAR APLICACAO
# ==========================================

pagina_inicio()
app.mainloop()
