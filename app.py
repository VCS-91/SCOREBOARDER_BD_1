import os
import tkinter as tk
import uuid
from tkinter import messagebox

import customtkinter as ctk

import conexao
import database as db

try:
    from PIL import Image
except ImportError:
    Image = None

CAMINHO_LOGO = os.path.join(conexao.pasta_base(), "logo.ico")


def logo_existe() -> bool:
    return os.path.isfile(CAMINHO_LOGO)


def aplicar_icone(janela) -> None:
    if not logo_existe():
        return

    def aplicar():
        try:
            janela.iconbitmap(CAMINHO_LOGO)
        except tk.TclError:
            pass

    janela.after(300, aplicar)

POSICOES = ["GOL", "LD", "ZAG", "LE", "VOL", "MC",
            "MEI", "MD", "ME", "PD", "PE", "ATA"]

FORMACOES = ["3-1-4-2", "3-4-1-2", "3-4-2-1", "3-4-3", "3-5-2",
             "4-1-2-1-2", "4-1-2-1-2(2)", "4-1-3-2", "4-1-4-1", "4-2-1-3",
             "4-2-2-2", "4-2-3-1", "4-2-3-1(2)", "4-2-4", "4-3-1-2",
             "4-3-2-1", "4-3-3", "4-3-3(2)", "4-3-3(3)", "4-3-3(4)",
             "4-4-1-1(2)", "4-4-2", "4-4-2(2)", "4-5-1", "4-5-1(2)",
             "5-2-1-2", "5-2-3", "5-3-2", "5-4-1"]

MAX_JOGOS_SEMANA = 15
ERRO_DUPLICADO = 1062
ERRO_REFERENCIADO = 1451

BG = "#720000"
PAINEL = "#450000"
CAIXA = "#5C0000"
OURO = "#FFD000"
TXT_OURO = "#FFD21F"
BOTAO_OURO = "#FFD700"
BOTAO_OURO_HOVER = "#E6C200"
NAV = "#8B0000"
NAV_HOVER = "#A30000"
NAV_SEL = "#1B4F7A"
SAIR = "#C62828"
SAIR_HOVER = "#E53935"
BRANCO = "#FFFFFF"
VERDE = "#35D04A"
LARANJA = "#FF4D1A"
VERMELHO = "#FF5A5A"
CINZA = "#C8A2A2"
AVISO = "#FFB86B"
CHIP_SEL = "#9C7A00"
CHIP = "#5A0000"

ctk.set_appearance_mode("dark")


class Invalido(Exception):
    pass


def descrever_erro(erro, codigo=None) -> str:
    if isinstance(erro, NotImplementedError):
        return f"⚠ {erro}"
    if isinstance(erro, db.ErroConexao):
        return f"🔌 {erro}"
    if isinstance(erro, db.ErroBanco):
        onde = f" na consulta {codigo}" if codigo else ""
        return f"❌ O MySQL recusou a operação{onde}.\nErro {erro.errno}: {erro.msg}"
    onde = f" ({codigo})" if codigo else ""
    return f"❌ Erro inesperado{onde}: {type(erro).__name__}: {erro}"


def ler_inteiro(entry, nome, minimo=0, maximo=None, padrao=None) -> int:
    texto = entry.get().strip()
    if not texto:
        if padrao is not None:
            return padrao
        raise Invalido(f"Preencha o campo '{nome}'.")
    if not texto.isdigit():
        raise Invalido(f"'{nome}' deve ser um número inteiro.")
    valor = int(texto)
    if valor < minimo or (maximo is not None and valor > maximo):
        faixa = f"de {minimo} a {maximo}" if maximo is not None else f"a partir de {minimo}"
        raise Invalido(f"'{nome}' deve ser {faixa}.")
    return valor


def ler_decimal(entry, nome, minimo, maximo) -> float:
    texto = entry.get().strip().replace(",", ".")
    if not texto:
        raise Invalido(f"Preencha o campo '{nome}'.")
    try:
        valor = float(texto)
    except ValueError:
        raise Invalido(f"'{nome}' deve ser um número (ex.: 7.5).") from None
    if not minimo <= valor <= maximo:
        raise Invalido(f"'{nome}' deve ficar entre {minimo:g} e {maximo:g}.")
    return round(valor, 1)


def num(valor, casas=0) -> str:
    return f"{float(valor or 0):.{casas}f}".replace(".", ",")


def nota_txt(valor) -> str:
    return "—" if valor is None else num(valor, 2)


def preencher(entry, valor):
    entry.delete(0, "end")
    if valor is not None and valor != "":
        entry.insert(0, str(valor))


def aviso(parent, msg):
    messagebox.showwarning("Aviso", msg, parent=parent)


def erro_msg(parent, msg):
    messagebox.showerror("Erro", msg, parent=parent)


def info(parent, msg):
    messagebox.showinfo("Sucesso", msg, parent=parent)


def confirmar(parent, msg) -> bool:
    return messagebox.askyesno("Confirmar", msg, parent=parent)


def F(tamanho, negrito=True, italico=False):
    return ctk.CTkFont(family="Arial", size=tamanho,
                       weight="bold" if negrito else "normal",
                       slant="italic" if italico else "roman")


def painel(master, borda=2):
    return ctk.CTkFrame(master, fg_color=PAINEL, border_color=OURO,
                        border_width=borda, corner_radius=14)


def rotulo(master, texto="", cor=TXT_OURO, tam=13, negrito=True, italico=False, **kw):
    return ctk.CTkLabel(master, text=texto, text_color=cor,
                        font=F(tam, negrito, italico), **kw)


def botao_ouro(master, texto, comando, largura=200, altura=36, tam=14):
    return ctk.CTkButton(master, text=texto, command=comando, width=largura,
                         height=altura, font=F(tam), fg_color=BOTAO_OURO,
                         hover_color=BOTAO_OURO_HOVER, text_color="#000000",
                         corner_radius=4)


def botao_vermelho(master, texto, comando, largura=120, altura=30, tam=12):
    return ctk.CTkButton(master, text=texto, command=comando, width=largura,
                         height=altura, font=F(tam), fg_color=SAIR,
                         hover_color=SAIR_HOVER, text_color=BRANCO, corner_radius=4)


def botao_contorno(master, texto, comando, largura=160, altura=30, tam=12):
    return ctk.CTkButton(master, text=texto, command=comando, width=largura,
                         height=altura, font=F(tam), fg_color=NAV,
                         hover_color=NAV_HOVER, text_color=TXT_OURO,
                         border_color=OURO, border_width=1, corner_radius=4)


def entrada(master, placeholder="", largura=150, altura=32, justify="left", tam=13):
    return ctk.CTkEntry(master, placeholder_text=placeholder, width=largura,
                        height=altura, justify=justify, font=F(tam, False),
                        fg_color=BG, border_color=OURO, border_width=2,
                        text_color=BRANCO, placeholder_text_color=CINZA,
                        corner_radius=4)


def caixa(master, valores, largura=150, comando=None):
    return ctk.CTkComboBox(master, values=valores, width=largura, command=comando,
                           state="readonly", fg_color=BG, border_color=OURO,
                           text_color=BRANCO, button_color=OURO,
                           button_hover_color=BOTAO_OURO_HOVER,
                           dropdown_fg_color=PAINEL, dropdown_text_color=BRANCO,
                           dropdown_hover_color=NAV)


def chips(master, valores, comando=None):
    seg = ctk.CTkSegmentedButton(master, values=valores, command=comando,
                                 font=F(12), fg_color="#3A0000",
                                 selected_color=CHIP_SEL,
                                 selected_hover_color=CHIP_SEL,
                                 unselected_color=CHIP, unselected_hover_color=NAV,
                                 text_color=BRANCO)
    seg.set(valores[0])
    return seg


def lista_rolavel(master):
    return ctk.CTkScrollableFrame(master, fg_color=PAINEL,
                                  scrollbar_button_color="#6B6B6B",
                                  scrollbar_button_hover_color="#8A8A8A")


def limpar(frame):
    for widget in frame.winfo_children():
        widget.destroy()


def mensagem(frame, texto, erro=False):
    rotulo(frame, texto, cor=AVISO if erro else CINZA, tam=12, negrito=False,
           italico=not erro, wraplength=420, justify="center").pack(pady=20, padx=10)


def clicavel(widget, comando):
    widget.bind("<Button-1>", lambda _e: comando())
    try:
        widget.configure(cursor="hand2")
    except (tk.TclError, ValueError):
        pass
    for filho in widget.winfo_children():
        clicavel(filho, comando)


def desenhar_barras(cv, rotulos, series, casas=0):
    cv.delete("all")
    w, h = cv.winfo_width(), cv.winfo_height()
    if w < 80 or h < 80:
        return
    if not rotulos:
        cv.create_text(w / 2, h / 2, text="Nenhuma WL com partidas ainda.",
                       fill=CINZA, font=("Arial", 14, "italic"))
        return

    esq, dirm, base = 45, 20, 30
    topo = 35 if len(series) > 1 else 20
    area_w, area_h = w - esq - dirm, h - topo - base
    maximo = max([float(v or 0) for _n, vals, _c in series for v in vals] + [1])
    if casas == 0:
        maximo = -(-maximo // 4) * 4

    for i in range(5):
        y = topo + area_h * i / 4
        cv.create_line(esq, y, w - dirm, y, fill="#5E1515")
        cv.create_text(esq - 8, y, text=num(maximo * (1 - i / 4), casas),
                       anchor="e", fill=CINZA, font=("Arial", 9))

    grupo = area_w / len(rotulos)
    largura = min(46, grupo * 0.75 / len(series))
    for i, rot in enumerate(rotulos):
        cx = esq + grupo * (i + 0.5)
        inicio = cx - largura * len(series) / 2
        for s, (_nome, valores, cor) in enumerate(series):
            valor = float(valores[i] or 0)
            x0 = inicio + s * largura
            altura = area_h * valor / maximo
            cv.create_rectangle(x0 + 2, topo + area_h - altura, x0 + largura - 2,
                                topo + area_h, fill=cor, outline="")
            cv.create_text(x0 + largura / 2, topo + area_h - altura - 9,
                           text=num(valor, casas), fill=BRANCO,
                           font=("Arial", 9, "bold"))
        cv.create_text(cx, h - base / 2, text=rot, fill=TXT_OURO,
                       font=("Arial", 10, "bold"))

    if len(series) > 1:
        x = w - dirm
        for nome, _vals, cor in reversed(series):
            cv.create_text(x, 12, text=nome, anchor="e", fill=BRANCO,
                           font=("Arial", 10, "bold"))
            x -= len(nome) * 7 + 8
            cv.create_rectangle(x - 12, 6, x, 18, fill=cor, outline="")
            x -= 22


def criar_campos_partida(master):
    c = {}
    f = ctk.CTkFrame(master, fg_color="transparent")
    c["frame"] = f
    rotulo(f, "Adversário").grid(row=0, column=0, columnspan=5, sticky="w", padx=4)
    c["adversario"] = entrada(f, "Nome do adversário")
    c["adversario"].grid(row=1, column=0, columnspan=5, sticky="ew", padx=4, pady=(0, 8))
    campos = [("gols_feitos", "Gols feitos"), ("gols_sofridos", "Gols sofridos"),
              ("posse", "Posse %"), ("finalizacoes", "Finalizações"),
              ("no_alvo", "No alvo")]
    for col, (chave, texto) in enumerate(campos):
        f.grid_columnconfigure(col, weight=1, uniform="campo")
        rotulo(f, texto, tam=12).grid(row=2, column=col, sticky="w", padx=4)
        c[chave] = entrada(f, "", 70, justify="center")
        c[chave].grid(row=3, column=col, sticky="ew", padx=4, pady=(0, 8))
    rotulo(f, "Resultado", tam=12).grid(row=4, column=0, sticky="w", padx=4)
    c["resultado"] = chips(f, ["Vitória", "Derrota"])
    c["resultado"].grid(row=5, column=0, columnspan=2, sticky="w", padx=4)
    rotulo(f, "Empate no tempo normal? Marque quem venceu na prorrogação/pênaltis.",
           cor=CINZA, tam=11, negrito=False, italico=True, wraplength=330,
           justify="left").grid(row=5, column=2, columnspan=3, sticky="w", padx=4)
    return c


def ler_campos_partida(c):
    adversario = c["adversario"].get().strip()
    if not adversario:
        raise Invalido("Digite o nome do adversário.")
    gf = ler_inteiro(c["gols_feitos"], "Gols feitos", 0, 99)
    gs = ler_inteiro(c["gols_sofridos"], "Gols sofridos", 0, 99)
    posse = ler_inteiro(c["posse"], "Posse %", 0, 100)
    fin = ler_inteiro(c["finalizacoes"], "Finalizações", 0, 99)
    alvo = ler_inteiro(c["no_alvo"], "No alvo", 0, 99)
    if alvo > fin:
        raise Invalido("Finalizações no alvo não podem passar do total de finalizações.")
    resultado = "vitoria" if c["resultado"].get() == "Vitória" else "derrota"
    if gf > gs and resultado == "derrota":
        raise Invalido("O placar indica vitória, mas o resultado marcado é derrota.")
    if gf < gs and resultado == "vitoria":
        raise Invalido("O placar indica derrota, mas o resultado marcado é vitória.")
    return adversario, gf, gs, posse, fin, alvo, resultado


def preencher_campos_partida(c, linha):
    _n, adversario, gf, gs, posse, fin, alvo, resultado = linha
    for chave, valor in [("adversario", adversario), ("gols_feitos", gf),
                         ("gols_sofridos", gs), ("posse", posse),
                         ("finalizacoes", fin), ("no_alvo", alvo)]:
        preencher(c[chave], valor)
    c["resultado"].set("Vitória" if resultado == "vitoria" else "Derrota")


def limpar_campos_partida(c):
    for chave in ("adversario", "gols_feitos", "gols_sofridos", "posse",
                  "finalizacoes", "no_alvo"):
        c[chave].delete(0, "end")
    c["resultado"].set("Vitória")


class Popup(ctk.CTkToplevel):
    def __init__(self, app, titulo, largura, altura):
        super().__init__(app)
        self.app = app
        self.title(titulo)
        self.configure(fg_color=BG)
        app.update_idletasks()
        x = app.winfo_rootx() + max(0, (app.winfo_width() - largura) // 2)
        y = app.winfo_rooty() + max(0, (app.winfo_height() - altura) // 2)
        self.geometry(f"{largura}x{altura}+{x}+{y}")
        self.transient(app)
        aplicar_icone(self)
        self.after(150, self._focar)

    def _focar(self):
        self.lift()
        self.focus_force()
        try:
            self.grab_set()
        except tk.TclError:
            pass


class PopupJogador(Popup):
    def __init__(self, app, linha, ao_mudar):
        super().__init__(app, linha[1], 720, 760)
        self.linha = linha
        self.ao_mudar = ao_mudar
        jid, nome, overall, posicao, ativo = linha

        topo = painel(self)
        topo.pack(fill="x", padx=16, pady=(16, 8))
        avatar = ctk.CTkFrame(topo, fg_color="#2A0000", width=90, height=120,
                              corner_radius=8)
        avatar.pack(side="left", padx=18, pady=16)
        avatar.pack_propagate(False)
        rotulo(avatar, "👤", cor=BRANCO, tam=40).pack(expand=True)
        dados = ctk.CTkFrame(topo, fg_color="transparent")
        dados.pack(side="left", fill="x", expand=True)
        rotulo(dados, nome, cor=BRANCO, tam=24).pack(anchor="w")
        rotulo(dados, f"Overall: {overall}", tam=18).pack(anchor="w")
        rotulo(dados, f"Posição: {posicao}", cor=BRANCO, tam=15,
               negrito=False).pack(anchor="w")
        rotulo(dados, "Ativo no elenco" if ativo else "Inativo (fora das próximas partidas)",
               cor=VERDE if ativo else CINZA, tam=13, negrito=False,
               italico=True).pack(anchor="w")

        edicao = painel(self)
        edicao.pack(fill="x", padx=16, pady=8)
        rotulo(edicao, "Editar jogador", tam=16).grid(row=0, column=0, columnspan=6,
                                                      sticky="w", padx=16, pady=(12, 6))
        rotulo(edicao, "Overall", tam=12).grid(row=1, column=0, padx=(16, 4))
        self.entry_overall = entrada(edicao, "", 60, justify="center")
        preencher(self.entry_overall, overall)
        self.entry_overall.grid(row=1, column=1, padx=4, pady=(0, 14))
        rotulo(edicao, "Posição", tam=12).grid(row=1, column=2, padx=(12, 4))
        self.combo_posicao = caixa(edicao, POSICOES, 90)
        self.combo_posicao.set(posicao)
        self.combo_posicao.grid(row=1, column=3, padx=4, pady=(0, 14))
        botao_ouro(edicao, "💾 Salvar", self.salvar, 100, 32, 13).grid(
            row=1, column=4, padx=6, pady=(0, 14))
        botao_contorno(edicao, "⏸ Desativar" if ativo else "▶ Ativar",
                       self.alternar_ativo, 110, 32).grid(row=1, column=5, padx=4,
                                                          pady=(0, 14))
        botao_vermelho(edicao, "🗑 Excluir", self.excluir, 100, 32).grid(
            row=1, column=6, padx=(4, 16), pady=(0, 14))

        com_sem = painel(self)
        com_sem.pack(fill="x", padx=16, pady=8)
        rotulo(com_sem, "Aproveitamento do time com e sem ele em campo",
               tam=16).pack(anchor="w", padx=16, pady=(12, 4))
        corpo = ctk.CTkFrame(com_sem, fg_color="transparent")
        corpo.pack(fill="x", padx=16, pady=(0, 12))
        linhas, erro = app.consultar("R12", db.aproveitamento_com_sem, jid)
        if erro:
            mensagem(corpo, erro, True)
        for situacao, jogos, vitorias, aproveitamento in linhas or []:
            cor = VERDE if (aproveitamento or 0) >= 50 else LARANJA
            linha_txt = ctk.CTkFrame(corpo, fg_color="transparent")
            linha_txt.pack(fill="x", pady=2)
            rotulo(linha_txt, situacao, cor=BRANCO, tam=14).pack(side="left")
            rotulo(linha_txt, f"{num(aproveitamento, 1)}%", cor=cor,
                   tam=16).pack(side="right")
            rotulo(linha_txt, f"{jogos} jogos · {num(vitorias)} vitórias  ",
                   cor=CINZA, tam=13, negrito=False).pack(side="right")

        hist = painel(self)
        hist.pack(fill="both", expand=True, padx=16, pady=(8, 16))
        rotulo(hist, "Histórico por Weekend League", tam=16).pack(anchor="w", padx=16,
                                                                  pady=(12, 4))
        lista = lista_rolavel(hist)
        lista.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        linhas, erro = app.consultar("R13", db.historico_jogador, jid)
        if erro:
            return mensagem(lista, erro, True)
        if not linhas:
            return mensagem(lista, "Ainda não há partidas registradas com ele no elenco.")
        cabecalho = ["WL", "Jogos", "Gols", "Assist.", "Nota média"]
        for col, texto in enumerate(cabecalho):
            lista.grid_columnconfigure(col, weight=1)
            rotulo(lista, texto, tam=12).grid(row=0, column=col, pady=4)
        for i, (semana, partidas, gols, assist, nota) in enumerate(linhas, start=1):
            valores = [f"WL {semana}", partidas, num(gols), num(assist), nota_txt(nota)]
            for col, valor in enumerate(valores):
                rotulo(lista, str(valor), cor=BRANCO, tam=13,
                       negrito=col == 0).grid(row=i, column=col, pady=2)

    def _feito(self):
        self.ao_mudar()
        self.destroy()

    def salvar(self):
        try:
            overall = ler_inteiro(self.entry_overall, "Overall", 1, 99)
        except Invalido as e:
            return aviso(self, str(e))
        if self.app.acao(db.atualizar_jogador, self.linha[0], overall,
                         self.combo_posicao.get(), codigo="J4", parent=self):
            self._feito()

    def alternar_ativo(self):
        if self.app.acao(db.definir_ativo, self.linha[0], not bool(self.linha[4]),
                         codigo="J5", parent=self):
            self._feito()

    def excluir(self):
        jid, nome = self.linha[0], self.linha[1]
        if not confirmar(self, f"Excluir o jogador '{nome}'?"):
            return
        try:
            db.excluir_jogador(jid)
        except db.ErroIntegridade as e:
            if e.errno != ERRO_REFERENCIADO:
                return erro_msg(self, descrever_erro(e, "J6/J7"))
            if not confirmar(self, f"'{nome}' já jogou partidas e não pode ser excluído "
                                   "sem apagar o histórico.\n\nDeseja desativá-lo?"):
                return
            if not self.app.acao(db.definir_ativo, jid, False, codigo="J5", parent=self):
                return
        except Exception as e:
            return erro_msg(self, descrever_erro(e, "J6/J7"))
        self._feito()


class PopupPartida(Popup):
    def __init__(self, app, semana, linha, ao_mudar):
        super().__init__(app, f"WL {semana} · Jogo {linha[0]}", 820, 800)
        self.semana, self.numero = semana, linha[0]
        self.ao_mudar = ao_mudar

        rotulo(self, f"Weekend League {semana} · Jogo {linha[0]}",
               tam=22).pack(pady=(14, 6))

        dados = painel(self)
        dados.pack(fill="x", padx=16, pady=6)
        self.campos = criar_campos_partida(dados)
        self.campos["frame"].pack(fill="x", padx=14, pady=(12, 6))
        preencher_campos_partida(self.campos, linha)
        botoes = ctk.CTkFrame(dados, fg_color="transparent")
        botoes.pack(pady=(4, 12))
        botao_ouro(botoes, "💾 Salvar alterações", self.salvar, 200).pack(side="left", padx=6)
        botao_vermelho(botoes, "🗑 Excluir partida", self.excluir, 170, 36,
                       13).pack(side="left", padx=6)

        jog = painel(self)
        jog.pack(fill="both", expand=True, padx=16, pady=(6, 16))
        rotulo(jog, "Jogadores nesta partida", tam=16).pack(anchor="w", padx=16,
                                                            pady=(12, 0))
        rotulo(jog, "Campos vazios = não jogou. Edite e clique em 💾, ou 🚫 para "
               "marcar que não jogou.", cor=CINZA, tam=11, negrito=False,
               italico=True).pack(anchor="w", padx=16)
        self.lista = lista_rolavel(jog)
        self.lista.pack(fill="both", expand=True, padx=12, pady=(4, 12))
        self.carregar_jogadores()

    def carregar_jogadores(self):
        limpar(self.lista)
        linhas, erro = self.app.consultar("P6", db.estatisticas_da_partida,
                                          self.semana, self.numero)
        if erro:
            return mensagem(self.lista, erro, True)
        if not linhas:
            return mensagem(self.lista, "Nenhum jogador ligado a esta partida.")
        self.lista.grid_columnconfigure(0, weight=1)
        for col, texto in enumerate(["Jogador", "Gols", "Assist.", "Nota"]):
            rotulo(self.lista, texto, tam=12).grid(row=0, column=col, padx=4, pady=4,
                                                  sticky="w" if col == 0 else "")
        for i, (jid, nome, posicao, gols, assist, nota) in enumerate(linhas, start=1):
            cor = BRANCO if nota is not None else CINZA
            rotulo(self.lista, f"{nome} ({posicao})", cor=cor, tam=13).grid(
                row=i, column=0, sticky="w", padx=4, pady=3)
            campos = []
            for col, valor in enumerate([gols, assist, nota], start=1):
                e = entrada(self.lista, "", 60, 28, justify="center")
                preencher(e, valor)
                e.grid(row=i, column=col, padx=4, pady=3)
                campos.append(e)
            botao_ouro(self.lista, "💾", lambda j=jid, c=campos, n=nome:
                       self.salvar_estat(j, n, *c), 40, 28).grid(row=i, column=4, padx=3)
            botao_vermelho(self.lista, "🚫", lambda j=jid: self.nao_jogou(j),
                           40, 28).grid(row=i, column=5, padx=3)

    def salvar_estat(self, jid, nome, e_gols, e_assist, e_nota):
        try:
            gols = ler_inteiro(e_gols, f"Gols de {nome}", 0, 99, padrao=0)
            assist = ler_inteiro(e_assist, f"Assistências de {nome}", 0, 99, padrao=0)
            nota = ler_decimal(e_nota, f"Nota de {nome}", 0, 10)
        except Invalido as e:
            return aviso(self, str(e))
        if self.app.acao(db.lancar_estatistica, jid, self.semana, self.numero,
                         gols, assist, nota, codigo="P2", parent=self):
            self.carregar_jogadores()
            self.ao_mudar()

    def nao_jogou(self, jid):
        if self.app.acao(db.marcar_nao_jogou, jid, self.semana, self.numero,
                         codigo="P7", parent=self):
            self.carregar_jogadores()
            self.ao_mudar()

    def salvar(self):
        try:
            dados = ler_campos_partida(self.campos)
        except Invalido as e:
            return aviso(self, str(e))
        if self.app.acao(db.atualizar_partida, self.semana, self.numero, *dados,
                         codigo="P4", parent=self):
            self.ao_mudar()
            info(self, "Partida atualizada!")

    def excluir(self):
        if not confirmar(self, f"Excluir o jogo {self.numero} da WL {self.semana}?\n\n"
                               "As estatísticas dos jogadores nele também serão apagadas."):
            return
        if self.app.acao(db.excluir_partida, self.semana, self.numero,
                         codigo="P5", parent=self):
            self.ao_mudar()
            self.destroy()


class Pagina(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app

    def atualizar(self):
        pass


class PaginaCadastro(Pagina):
    def __init__(self, master, app):
        super().__init__(master, app)
        self.grid_columnconfigure((0, 1), weight=1, uniform="col")
        self.grid_rowconfigure(0, weight=1)
        self.formacao_escolhida = None
        self.posicao_escolhida = None

        esq = painel(self)
        esq.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        rotulo(esq, "Formação Tática", tam=30).pack(pady=(18, 10))
        grade = ctk.CTkFrame(esq, fg_color="transparent")
        grade.pack(fill="both", expand=True, padx=18)
        self.botoes_formacao = {}
        for i, formacao in enumerate(FORMACOES):
            b = ctk.CTkButton(grade, text=formacao, font=F(13), fg_color=BG,
                              hover_color=NAV_HOVER, border_color=OURO,
                              border_width=1, corner_radius=4, text_color=BRANCO,
                              command=lambda f=formacao: self.escolher_formacao(f))
            b.grid(row=i // 5, column=i % 5, sticky="nsew", padx=3, pady=3)
            self.botoes_formacao[formacao] = b
        for c in range(5):
            grade.grid_columnconfigure(c, weight=1, uniform="f")
        for r in range((len(FORMACOES) + 4) // 5):
            grade.grid_rowconfigure(r, weight=1, uniform="f")

        self.frame_nome_novo = ctk.CTkFrame(esq, fg_color="transparent")
        rotulo(self.frame_nome_novo, "Nome do seu time (não poderá ser alterado):",
               tam=12).pack(side="left", padx=(0, 8))
        self.entry_nome_novo = entrada(self.frame_nome_novo, "Ex.: Meu Time FC", 240)
        self.entry_nome_novo.pack(side="left")
        self.label_formacao = rotulo(esq, "", cor=CINZA, tam=12, negrito=False,
                                     italico=True)
        self.label_formacao.pack(pady=(10, 0))
        self.btn_confirmar = botao_ouro(esq, "💾  Confirmar Escolha",
                                        self.confirmar_formacao, 280, 48, 17)
        self.btn_confirmar.pack(pady=(8, 20))

        dir_ = painel(self)
        dir_.grid(row=0, column=1, sticky="nsew")
        rotulo(dir_, "Cadastrar Jogador no Elenco", tam=30).pack(pady=(18, 10))
        self.entry_nome = entrada(dir_, "✎  Digite o nome do jogador...", altura=40,
                                  tam=14)
        self.entry_nome.pack(fill="x", padx=24)
        self.entry_nome.bind("<KeyRelease>", lambda _e: self.atualizar_previa())

        meio = ctk.CTkFrame(dir_, fg_color=PAINEL, border_color=OURO, border_width=1,
                            corner_radius=8)
        meio.pack(fill="both", expand=True, padx=24, pady=12)
        linha_ovr = ctk.CTkFrame(meio, fg_color="transparent")
        linha_ovr.pack(pady=(18, 6))
        rotulo(linha_ovr, "Overall", tam=16).pack(side="left", padx=8)
        self.entry_overall = entrada(linha_ovr, "1 a 99", 100, 40, "center", 18)
        self.entry_overall.pack(side="left")
        self.entry_overall.bind("<KeyRelease>", lambda _e: self.atualizar_previa())
        rotulo(meio, "Posição", tam=16).pack(pady=(10, 6))
        grade_pos = ctk.CTkFrame(meio, fg_color="transparent")
        grade_pos.pack(fill="x", padx=30)
        self.botoes_posicao = {}
        for i, pos in enumerate(POSICOES):
            b = ctk.CTkButton(grade_pos, text=pos, font=F(14), height=44, fg_color=BG,
                              hover_color=NAV_HOVER, border_color=OURO, border_width=1,
                              corner_radius=4, text_color=BRANCO,
                              command=lambda p=pos: self.escolher_posicao(p))
            b.grid(row=i // 6, column=i % 6, sticky="ew", padx=3, pady=3)
            grade_pos.grid_columnconfigure(i % 6, weight=1, uniform="p")
            self.botoes_posicao[pos] = b
        rotulo(meio, "O jogador entra ativo e passa a aparecer nas próximas partidas.",
               cor=CINZA, tam=12, negrito=False, italico=True).pack(pady=(10, 12))

        previa = ctk.CTkFrame(dir_, fg_color=PAINEL, border_color=OURO, border_width=2,
                              corner_radius=10, height=230)
        previa.pack(fill="x", padx=24, pady=(0, 12))
        previa.pack_propagate(False)
        centro = ctk.CTkFrame(previa, fg_color="transparent")
        centro.pack(expand=True)
        avatar = ctk.CTkFrame(centro, fg_color="#2A0000", width=100, height=170,
                              corner_radius=8)
        avatar.pack(side="left", padx=(0, 30))
        avatar.pack_propagate(False)
        rotulo(avatar, "👤", cor=BRANCO, tam=34).pack(expand=True)
        textos = ctk.CTkFrame(centro, fg_color="transparent")
        textos.pack(side="left")
        self.prev_nome = rotulo(textos, "Nenhum selecionado", cor=BRANCO, tam=24)
        self.prev_nome.pack(anchor="w")
        self.prev_ovr = rotulo(textos, "Overall: --", tam=19)
        self.prev_ovr.pack(anchor="w")
        self.prev_pos = rotulo(textos, "Posição: --", cor=BRANCO, tam=17, negrito=False)
        self.prev_pos.pack(anchor="w")
        rotulo(textos, "Status: ativo", cor=CINZA, tam=15, negrito=False,
               italico=True).pack(anchor="w")

        botao_ouro(dir_, "☑  Cadastrar Jogador", self.cadastrar_jogador, 320, 46,
                   17).pack(pady=(0, 18))

    def atualizar(self):
        time = self.app.time
        self.formacao_escolhida = time[1] if time else self.formacao_escolhida
        self.pintar_formacoes()
        self.frame_nome_novo.pack_forget()
        if self.app.erro_time:
            self.label_formacao.configure(text=self.app.erro_time, text_color=AVISO)
        elif time:
            self.label_formacao.configure(
                text=f"Time: {time[0]}  ·  formação atual: {time[1]}", text_color=CINZA)
        else:
            self.frame_nome_novo.pack(before=self.label_formacao, pady=(12, 0))
            self.label_formacao.configure(
                text="Nenhum time cadastrado. Escolha a formação, dê um nome e confirme.",
                text_color=CINZA)

    def escolher_formacao(self, formacao):
        self.formacao_escolhida = formacao
        self.pintar_formacoes()

    def pintar_formacoes(self):
        for formacao, b in self.botoes_formacao.items():
            b.configure(fg_color=NAV_SEL if formacao == self.formacao_escolhida else BG)

    def confirmar_formacao(self):
        if not self.formacao_escolhida:
            return aviso(self, "Escolha uma formação.")
        if self.app.time:
            ok = self.app.acao(db.atualizar_formacao, self.app.time[0],
                               self.formacao_escolhida, codigo="T3")
            msg = f"Formação alterada para {self.formacao_escolhida}."
        else:
            nome = self.entry_nome_novo.get().strip()
            if not nome:
                return aviso(self, "Digite o nome do seu time.")
            ok = self.app.acao(db.cadastrar_time, nome, self.formacao_escolhida,
                               codigo="T1",
                               mensagens={ERRO_DUPLICADO: "Já existe um time com esse nome."})
            msg = f"Time '{nome}' cadastrado com a formação {self.formacao_escolhida}!"
        if ok:
            self.app.atualizar_time()
            self.atualizar()
            info(self, msg)

    def escolher_posicao(self, posicao):
        self.posicao_escolhida = posicao
        for pos, b in self.botoes_posicao.items():
            b.configure(fg_color=NAV_SEL if pos == posicao else BG)
        self.atualizar_previa()

    def atualizar_previa(self):
        nome = self.entry_nome.get().strip()
        overall = self.entry_overall.get().strip()
        self.prev_nome.configure(text=nome or "Nenhum selecionado")
        self.prev_ovr.configure(text=f"Overall: {overall or '--'}")
        self.prev_pos.configure(text=f"Posição: {self.posicao_escolhida or '--'}")

    def cadastrar_jogador(self):
        nome_time = self.app.exigir_time(self)
        if not nome_time:
            return
        nome = self.entry_nome.get().strip()
        try:
            if not nome:
                raise Invalido("Digite o nome do jogador.")
            overall = ler_inteiro(self.entry_overall, "Overall", 1, 99)
            if not self.posicao_escolhida:
                raise Invalido("Escolha a posição do jogador.")
        except Invalido as e:
            return aviso(self, str(e))
        if self.app.acao(db.cadastrar_jogador, uuid.uuid4().hex[:8], nome, overall,
                         self.posicao_escolhida, nome_time, codigo="J1",
                         mensagens={ERRO_DUPLICADO: f"Já existe um jogador chamado '{nome}'."}):
            info(self, f"Jogador '{nome}' adicionado ao elenco!")
            self.entry_nome.delete(0, "end")
            self.entry_overall.delete(0, "end")
            self.escolher_posicao(None)


class PaginaMeuTime(Pagina):
    def __init__(self, master, app):
        super().__init__(master, app)
        self.grid_columnconfigure((0, 1, 2), weight=1, uniform="col")
        self.grid_rowconfigure(0, weight=1)

        col1 = ctk.CTkFrame(self, fg_color="transparent")
        col1.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        col1.grid_rowconfigure(2, weight=1)
        col1.grid_columnconfigure(0, weight=1)

        card = painel(col1)
        card.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        rotulo(card, "Sua Formação", tam=18).pack(pady=(12, 0))
        self.label_formacao = rotulo(card, "Nenhuma", cor=BRANCO, tam=26)
        self.label_formacao.pack()
        botao_vermelho(card, "✏  Alterar", lambda: app.mostrar("Cadastro"), 140,
                       28).pack(pady=(4, 16))

        card = painel(col1)
        card.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        rotulo(card, "Nome do Time", tam=18).pack(pady=(12, 6))
        self.entry_nome_time = entrada(card, "Nome do time", justify="center")
        self.entry_nome_time.pack(fill="x", padx=20)
        self.btn_nome = botao_ouro(card, "Salvar Nome", self.criar_time, 140, 28, 12)
        self.btn_nome.pack(pady=8)
        self.label_nome_info = rotulo(card, "", cor=CINZA, tam=11, negrito=False,
                                      italico=True, wraplength=340)
        self.label_nome_info.pack(pady=(0, 12))

        card = painel(col1)
        card.grid(row=2, column=0, sticky="nsew")
        rotulo(card, "Jogadores do Elenco", tam=18).pack(pady=(12, 0))
        rotulo(card, "Clique num jogador para editar, desativar ou excluir.",
               cor=CINZA, tam=11, negrito=False, italico=True).pack()
        self.lista_elenco = lista_rolavel(card)
        self.lista_elenco.pack(fill="both", expand=True, padx=12, pady=(4, 12))

        card = painel(self)
        card.grid(row=0, column=1, sticky="nsew", padx=10)
        rotulo(card, "Geral", tam=24).pack(pady=(12, 4))
        self.lista_geral = lista_rolavel(card)
        self.lista_geral.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        col3 = ctk.CTkFrame(self, fg_color="transparent")
        col3.grid(row=0, column=2, sticky="nsew", padx=(10, 0))
        col3.grid_columnconfigure(0, weight=1)
        self.listas_ranking = {}
        for i, titulo in enumerate(["⚽  Artilheiros", "🅰  Maiores Assistentes",
                                    "⭐  Maiores Notas Médias"]):
            col3.grid_rowconfigure(i, weight=1, uniform="r")
            card = painel(col3)
            card.grid(row=i, column=0, sticky="nsew", pady=(0 if i == 0 else 10, 0))
            rotulo(card, titulo, tam=16).pack(pady=(10, 2))
            lista = lista_rolavel(card)
            lista.pack(fill="both", expand=True, padx=12, pady=(0, 10))
            self.listas_ranking[i] = lista

        self.min_regulares = "3"
        self.nota_regulares = "6.0"

    def atualizar(self):
        self.app.carregar_jogadores()
        self.atualizar_time()
        self.atualizar_elenco()
        self.atualizar_geral()
        self.atualizar_rankings()

    def atualizar_time(self):
        time = self.app.time
        self.entry_nome_time.configure(state="normal")
        self.entry_nome_time.delete(0, "end")
        if time:
            self.label_formacao.configure(text=time[1])
            self.entry_nome_time.insert(0, time[0])
            self.entry_nome_time.configure(state="disabled")
            self.btn_nome.pack_forget()
            self.label_nome_info.configure(
                text="O nome identifica o time no banco (chave primária) e não pode "
                     "ser alterado.", text_color=CINZA)
        else:
            self.label_formacao.configure(text="Nenhuma")
            self.btn_nome.pack(before=self.label_nome_info, pady=8)
            self.label_nome_info.configure(
                text=self.app.erro_time or "Nenhum time cadastrado. Ele será criado "
                     "com a formação 4-3-3; troque depois na aba Cadastro.",
                text_color=AVISO if self.app.erro_time else CINZA)

    def criar_time(self):
        nome = self.entry_nome_time.get().strip()
        if not nome:
            return aviso(self, "Digite o nome do time.")
        if self.app.acao(db.cadastrar_time, nome, "4-3-3", codigo="T1"):
            self.app.atualizar_time()
            self.atualizar_time()
            info(self, f"Time '{nome}' cadastrado!")

    def atualizar_elenco(self):
        lista = self.lista_elenco
        limpar(lista)
        if self.app.erro_jogadores:
            return mensagem(lista, self.app.erro_jogadores, True)
        if not self.app.jogadores:
            return mensagem(lista, "Nenhum jogador no elenco.")
        for linha in self.app.jogadores:
            jid, nome, overall, posicao, ativo = linha
            row = ctk.CTkFrame(lista, fg_color=BG if ativo else "#3A0000",
                               corner_radius=6)
            row.pack(fill="x", pady=2)
            rotulo(row, f"[{overall}]", tam=13, width=46).pack(side="left", padx=(8, 4),
                                                              pady=5)
            rotulo(row, nome + ("" if ativo else "  (inativo)"),
                   cor=BRANCO if ativo else CINZA, tam=13,
                   negrito=bool(ativo)).pack(side="left")
            rotulo(row, posicao, tam=12).pack(side="right", padx=10)
            clicavel(row, lambda l=linha: self.app.abrir_jogador(l))

    def atualizar_geral(self):
        lista = self.lista_geral
        limpar(lista)

        rotulo(lista, "Desempenho por posição", tam=15).pack(anchor="w", pady=(6, 4))
        tabela = ctk.CTkFrame(lista, fg_color="transparent")
        tabela.pack(fill="x")
        linhas, erro = self.app.consultar("R10", db.desempenho_por_posicao)
        if erro:
            mensagem(tabela, erro, True)
        elif not linhas:
            mensagem(tabela, "Nenhum jogador cadastrado.")
        else:
            cab = ["POS", "JOG.", "PART.", "G", "A", "NOTA"]
            for col, texto in enumerate(cab):
                tabela.grid_columnconfigure(col, weight=1)
                rotulo(tabela, texto, tam=12).grid(row=0, column=col, pady=3)
            for i, (pos, jogadores, partidas, gols, assist, nota) in enumerate(linhas, 1):
                for col, valor in enumerate([pos, jogadores, partidas, num(gols),
                                             num(assist), nota_txt(nota)]):
                    rotulo(tabela, str(valor), cor=TXT_OURO if col == 0 else BRANCO,
                           tam=13, negrito=col == 0).grid(row=i, column=col, pady=1)

        ctk.CTkFrame(lista, fg_color=OURO, height=1).pack(fill="x", pady=14)
        rotulo(lista, "Jogadores regulares", tam=15).pack(anchor="w")
        rotulo(lista, "Jogaram pelo menos N partidas e nunca tiveram nota abaixo do "
               "mínimo.", cor=CINZA, tam=11, negrito=False, italico=True,
               wraplength=380, justify="left").pack(anchor="w")
        filtros = ctk.CTkFrame(lista, fg_color="transparent")
        filtros.pack(anchor="w", pady=6)
        rotulo(filtros, "Mín. jogos", tam=12).pack(side="left", padx=(0, 4))
        self.entry_min = entrada(filtros, "", 50, 28, "center")
        self.entry_min.insert(0, self.min_regulares)
        self.entry_min.pack(side="left")
        rotulo(filtros, "Nota mín.", tam=12).pack(side="left", padx=(10, 4))
        self.entry_nota = entrada(filtros, "", 55, 28, "center")
        self.entry_nota.insert(0, self.nota_regulares)
        self.entry_nota.pack(side="left")
        botao_contorno(filtros, "Filtrar", self.filtrar_regulares, 70, 28).pack(
            side="left", padx=10)
        self.frame_regulares = ctk.CTkFrame(lista, fg_color="transparent")
        self.frame_regulares.pack(fill="x")
        self.filtrar_regulares()

    def filtrar_regulares(self):
        frame = self.frame_regulares
        limpar(frame)
        try:
            minimo = ler_inteiro(self.entry_min, "Mín. jogos", 1)
            nota = ler_decimal(self.entry_nota, "Nota mín.", 0, 10)
        except Invalido as e:
            return mensagem(frame, str(e), True)
        self.min_regulares, self.nota_regulares = str(minimo), str(nota)
        linhas, erro = self.app.consultar("R11", db.jogadores_regulares, minimo, nota)
        if erro:
            return mensagem(frame, erro, True)
        if not linhas:
            return mensagem(frame, "Nenhum jogador atende a esse filtro.")
        for nome, posicao, partidas, media in linhas:
            row = ctk.CTkFrame(frame, fg_color=BG, corner_radius=6)
            row.pack(fill="x", pady=2)
            rotulo(row, f"{nome} ({posicao})", cor=BRANCO, tam=13).pack(side="left",
                                                                        padx=8, pady=4)
            rotulo(row, f"⭐ {nota_txt(media)}", tam=13).pack(side="right", padx=8)
            rotulo(row, f"{partidas} jogos", cor=CINZA, tam=12,
                   negrito=False).pack(side="right")
            clicavel(row, lambda n=nome: self.app.abrir_jogador_por_nome(n))

    def atualizar_rankings(self):
        consultas = [
            ("R4", db.ranking_artilheiros, (), lambda l: f"⚽ {num(l[3])}"),
            ("R5", db.ranking_assistencias, (), lambda l: f"🅰 {num(l[4])}"),
            ("R6", db.ranking_notas, (1,), lambda l: f"⭐ {nota_txt(l[5])}"),
        ]
        for i, (codigo, funcao, args, valor) in enumerate(consultas):
            lista = self.listas_ranking[i]
            limpar(lista)
            linhas, erro = self.app.consultar(codigo, funcao, *args)
            if erro:
                mensagem(lista, erro, True)
                continue
            if not linhas:
                mensagem(lista, "Nenhuma partida registrada ainda.")
                continue
            for pos, linha in enumerate(linhas, start=1):
                row = ctk.CTkFrame(lista, fg_color=BG if pos > 3 else NAV,
                                   corner_radius=6)
                row.pack(fill="x", pady=2)
                rotulo(row, f"{pos}º", tam=13, width=34).pack(side="left", padx=(6, 2),
                                                             pady=4)
                rotulo(row, f"{linha[0]} ({linha[1]})", cor=BRANCO,
                       tam=13).pack(side="left")
                rotulo(row, valor(linha), tam=13).pack(side="right", padx=10)
                clicavel(row, lambda n=linha[0]: self.app.abrir_jogador_por_nome(n))


class PaginaWL(Pagina):
    def __init__(self, master, app):
        super().__init__(master, app)
        self.menu = ctk.CTkFrame(self, fg_color="transparent")
        self.menu.grid_columnconfigure(0, weight=1)
        self.subtitulos = {}
        opcoes = [("Iniciar Weekend League", self.iniciar_wl),
                  ("Weekend League Atual", self.abrir_atual),
                  ("Histórico", self.abrir_historico)]
        for i, (titulo, comando) in enumerate(opcoes):
            self.menu.grid_rowconfigure(i, weight=1, uniform="m")
            card = painel(self.menu)
            card.grid(row=i, column=0, sticky="nsew", pady=(0 if i == 0 else 12, 0))
            centro = ctk.CTkFrame(card, fg_color="transparent")
            centro.place(relx=0.5, rely=0.5, anchor="center")
            rotulo(centro, titulo, tam=36).pack()
            self.subtitulos[titulo] = rotulo(centro, "", cor=CINZA, tam=15,
                                             negrito=False, italico=True)
            self.subtitulos[titulo].pack(pady=(6, 0))
            clicavel(card, comando)
            card.bind("<Enter>", lambda _e, c=card: c.configure(border_color=BRANCO))
            card.bind("<Leave>", lambda _e, c=card: c.configure(border_color=OURO))

        self.detalhe = DetalheWL(self, app)
        self.historico = HistoricoWL(self, app)
        self.sub = self.menu
        self.menu.pack(fill="both", expand=True)

    def mostrar_sub(self, quadro):
        for q in (self.menu, self.detalhe, self.historico):
            q.pack_forget()
        self.sub = quadro
        quadro.pack(fill="both", expand=True)

    def atualizar(self):
        if self.sub is self.detalhe:
            self.detalhe.atualizar()
        elif self.sub is self.historico:
            self.historico.atualizar()
        else:
            self.voltar()

    def voltar(self):
        self.mostrar_sub(self.menu)
        semanas, erro = self.app.consultar("S2", db.listar_semanas)
        if erro:
            for lbl in self.subtitulos.values():
                lbl.configure(text=erro, text_color=AVISO)
            return
        for lbl in self.subtitulos.values():
            lbl.configure(text_color=CINZA)
        proxima = max(semanas, default=0) + 1
        self.subtitulos["Iniciar Weekend League"].configure(
            text=f"Começar a WL {proxima}")
        self.subtitulos["Histórico"].configure(
            text=f"{len(semanas)} WL(s) registrada(s)" if semanas else "Nenhuma WL ainda")
        if not semanas:
            self.subtitulos["Weekend League Atual"].configure(text="Nenhuma WL iniciada")
            return
        atual = max(semanas)
        resumo, _ = self.app.consultar("R1", db.resumo_semana, atual)
        v, d = (resumo[9], resumo[10]) if resumo else (0, 0)
        self.subtitulos["Weekend League Atual"].configure(
            text=f"WL {atual}  ·  {num(v)}V - {num(d)}D")

    def iniciar_wl(self):
        nome_time = self.app.exigir_time(self)
        if not nome_time:
            return
        semanas, erro = self.app.consultar("S2", db.listar_semanas)
        if erro:
            return erro_msg(self, erro)
        proxima = max(semanas, default=0) + 1
        if not confirmar(self, f"Iniciar a Weekend League {proxima}?"):
            return
        if self.app.acao(db.cadastrar_semana, proxima, nome_time, codigo="S1",
                         mensagens={ERRO_DUPLICADO: f"A WL {proxima} já existe."}):
            self.abrir_semana(proxima)

    def abrir_atual(self):
        semanas, erro = self.app.consultar("S2", db.listar_semanas)
        if erro:
            return erro_msg(self, erro)
        if not semanas:
            return aviso(self, "Nenhuma WL iniciada ainda. Clique em "
                               "'Iniciar Weekend League'.")
        self.abrir_semana(max(semanas))

    def abrir_semana(self, semana):
        self.mostrar_sub(self.detalhe)
        self.detalhe.carregar(semana)

    def abrir_historico(self):
        self.mostrar_sub(self.historico)
        self.historico.atualizar()


class DetalheWL(ctk.CTkFrame):
    def __init__(self, pagina, app):
        super().__init__(pagina, fg_color="transparent")
        self.pagina, self.app = pagina, app
        self.semana = None
        self.proximo_jogo = None
        self.linhas_jogou = []

        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.pack(fill="x", pady=(0, 10))
        botao_contorno(barra, "←  Voltar", pagina.voltar, 110, 34, 13).pack(side="left")
        self.label_titulo = rotulo(barra, "", tam=28)
        self.label_titulo.pack(side="left", padx=20)
        self.label_placar = ctk.CTkFrame(barra, fg_color="transparent")
        self.label_placar.pack(side="left")
        self.label_v = rotulo(self.label_placar, "", cor=VERDE, tam=24)
        self.label_v.pack(side="left")
        rotulo(self.label_placar, " - ", cor=BRANCO, tam=24).pack(side="left")
        self.label_d = rotulo(self.label_placar, "", cor=VERMELHO, tam=24)
        self.label_d.pack(side="left")
        self.label_jogo = rotulo(barra, "", cor=CINZA, tam=15, negrito=False)
        self.label_jogo.pack(side="right", padx=10)

        corpo = ctk.CTkFrame(self, fg_color="transparent")
        corpo.pack(fill="both", expand=True)
        corpo.grid_columnconfigure(0, weight=3, uniform="d")
        corpo.grid_columnconfigure(1, weight=2, uniform="d")
        corpo.grid_rowconfigure(0, weight=3)
        corpo.grid_rowconfigure(1, weight=2)

        reg = painel(corpo)
        reg.grid(row=0, column=0, rowspan=2, sticky="nsew", padx=(0, 16))
        rotulo(reg, "Registrar Partida", tam=22).pack(pady=(14, 6))
        self.campos = criar_campos_partida(reg)
        self.campos["frame"].pack(fill="x", padx=18)
        rotulo(reg, "Quem jogou", tam=16).pack(anchor="w", padx=22, pady=(12, 0))
        rotulo(reg, "Marque quem entrou em campo. Gols/assistências vazios = 0; a nota "
               "é obrigatória.", cor=CINZA, tam=11, negrito=False,
               italico=True).pack(anchor="w", padx=22)
        self.lista_jogou = lista_rolavel(reg)
        self.lista_jogou.pack(fill="both", expand=True, padx=18, pady=6)
        self.btn_salvar = botao_ouro(reg, "💾  Salvar Partida", self.salvar, 260, 44, 16)
        self.btn_salvar.pack(pady=(4, 16))

        partidas = painel(corpo)
        partidas.grid(row=0, column=1, sticky="nsew", pady=(0, 12))
        rotulo(partidas, "Partidas", tam=20).pack(pady=(12, 0))
        rotulo(partidas, "Clique numa partida para editar ou excluir.", cor=CINZA,
               tam=11, negrito=False, italico=True).pack()
        self.lista_partidas = lista_rolavel(partidas)
        self.lista_partidas.pack(fill="both", expand=True, padx=12, pady=(4, 12))

        dest = painel(corpo)
        dest.grid(row=1, column=1, sticky="nsew")
        rotulo(dest, "⭐  Destaques da WL", tam=18).pack(pady=(10, 2))
        self.lista_destaques = lista_rolavel(dest)
        self.lista_destaques.pack(fill="both", expand=True, padx=12, pady=(0, 10))

    def carregar(self, semana):
        self.semana = semana
        limpar_campos_partida(self.campos)
        self.atualizar()

    def atualizar(self):
        semana = self.semana
        self.label_titulo.configure(text=f"Weekend League {semana}")

        resumo, _ = self.app.consultar("R1", db.resumo_semana, semana)
        self.label_v.configure(text=f"{num(resumo[9]) if resumo else 0}V")
        self.label_d.configure(text=f"{num(resumo[10]) if resumo else 0}D")

        numero, erro = self.app.consultar("S4", db.proximo_numero_jogo, semana)
        self.proximo_jogo = int(numero) if numero is not None else None
        if erro:
            self.label_jogo.configure(text=erro, text_color=AVISO)
        elif self.proximo_jogo > MAX_JOGOS_SEMANA:
            self.label_jogo.configure(text=f"WL completa ({MAX_JOGOS_SEMANA} jogos)",
                                      text_color=AVISO)
        else:
            self.label_jogo.configure(
                text=f"Próximo: jogo {self.proximo_jogo} de {MAX_JOGOS_SEMANA}",
                text_color=CINZA)
        completa = self.proximo_jogo is None or self.proximo_jogo > MAX_JOGOS_SEMANA
        self.btn_salvar.configure(state="disabled" if completa else "normal")

        self.atualizar_jogou()
        self.atualizar_partidas()
        self.atualizar_destaques()

    def atualizar_jogou(self):
        lista = self.lista_jogou
        limpar(lista)
        self.linhas_jogou = []
        jogadores, erro = self.app.consultar("J3", db.listar_jogadores_ativos)
        if erro:
            return mensagem(lista, erro, True)
        if not jogadores:
            return mensagem(lista, "Nenhum jogador ativo. Cadastre na aba Cadastro.")
        lista.grid_columnconfigure(0, weight=1)
        for col, texto in enumerate(["Jogador", "Gols", "Assist.", "Nota"]):
            rotulo(lista, texto, tam=12).grid(row=0, column=col, padx=6, pady=3,
                                             sticky="w" if col == 0 else "")
        for i, (jid, nome, overall, posicao) in enumerate(jogadores, start=1):
            marcado = tk.BooleanVar(value=False)
            ctk.CTkCheckBox(lista, text=f"[{overall}] {nome} ({posicao})",
                            variable=marcado, font=F(13, False), text_color=BRANCO,
                            fg_color=NAV_SEL, hover_color=NAV_HOVER,
                            border_color=OURO, checkmark_color=BRANCO).grid(
                row=i, column=0, sticky="w", padx=6, pady=2)
            campos = {"id": jid, "nome": nome, "jogou": marcado}
            for col, chave in enumerate(("gols", "assist", "nota"), start=1):
                campos[chave] = entrada(lista, "0" if chave != "nota" else "", 55, 28,
                                        "center")
                campos[chave].grid(row=i, column=col, padx=4, pady=2)
            self.linhas_jogou.append(campos)

    def atualizar_partidas(self):
        lista = self.lista_partidas
        limpar(lista)
        linhas, erro = self.app.consultar("P3", db.listar_partidas_semana, self.semana)
        if erro:
            return mensagem(lista, erro, True)
        if not linhas:
            return mensagem(lista, "Nenhuma partida registrada nesta WL.")
        for linha in linhas:
            numero, adversario, gf, gs, _p, _f, _a, resultado = linha
            vitoria = resultado == "vitoria"
            row = ctk.CTkFrame(lista, fg_color=BG, corner_radius=6, border_width=1,
                               border_color=VERDE if vitoria else VERMELHO)
            row.pack(fill="x", pady=3)
            rotulo(row, f"Jogo {numero}", tam=13, width=70).pack(side="left", padx=8,
                                                                pady=6)
            rotulo(row, f"vs {adversario or '—'}", cor=BRANCO, tam=13,
                   negrito=False).pack(side="left")
            rotulo(row, "V" if vitoria else "D", cor=VERDE if vitoria else VERMELHO,
                   tam=16, width=26).pack(side="right", padx=(4, 10))
            rotulo(row, f"{gf} x {gs}", cor=BRANCO, tam=16).pack(side="right", padx=6)
            clicavel(row, lambda l=linha: PopupPartida(self.app, self.semana, l,
                                                       self.atualizar))

    def atualizar_destaques(self):
        lista = self.lista_destaques
        limpar(lista)
        linhas, erro = self.app.consultar("R7", db.ranking_semana, self.semana)
        if erro:
            return mensagem(lista, erro, True)
        if not linhas:
            return mensagem(lista, "Os destaques aparecem depois da primeira partida.")
        for pos, (nome, posicao, partidas, gols, assist, nota) in enumerate(linhas, 1):
            row = ctk.CTkFrame(lista, fg_color=NAV if pos <= 3 else BG, corner_radius=6)
            row.pack(fill="x", pady=2)
            rotulo(row, f"{pos}º {nome} ({posicao})", cor=BRANCO, tam=13).pack(
                side="left", padx=8, pady=4)
            rotulo(row, f"⭐ {nota_txt(nota)}", tam=13).pack(side="right", padx=8)
            rotulo(row, f"{partidas}J  {num(gols)}G  {num(assist)}A", cor=CINZA, tam=12,
                   negrito=False).pack(side="right", padx=6)
            clicavel(row, lambda n=nome: self.app.abrir_jogador_por_nome(n))

    def salvar(self):
        if self.proximo_jogo is None or self.proximo_jogo > MAX_JOGOS_SEMANA:
            return aviso(self, "Esta WL não aceita mais partidas.")
        try:
            dados = ler_campos_partida(self.campos)
            participacoes = []
            for linha in self.linhas_jogou:
                if not linha["jogou"].get():
                    continue
                nome = linha["nome"]
                gols = ler_inteiro(linha["gols"], f"Gols de {nome}", 0, 99, padrao=0)
                assist = ler_inteiro(linha["assist"], f"Assistências de {nome}", 0, 99,
                                     padrao=0)
                nota = ler_decimal(linha["nota"], f"Nota de {nome}", 0, 10)
                participacoes.append((linha["id"], gols, assist, nota))
            if sum(p[1] for p in participacoes) > dados[1]:
                raise Invalido("A soma dos gols dos jogadores passa dos gols feitos.")
            if sum(p[2] for p in participacoes) > dados[1]:
                raise Invalido("A soma das assistências passa dos gols feitos.")
        except Invalido as e:
            return aviso(self, str(e))
        if not participacoes and not confirmar(
                self, "Nenhum jogador foi marcado como 'jogou'. Salvar mesmo assim?"):
            return
        numero = self.proximo_jogo
        if self.app.acao(db.registrar_partida_completa, self.semana, numero, *dados,
                         participacoes, codigo="P1/P2",
                         mensagens={ERRO_DUPLICADO: f"O jogo {numero} desta WL já existe."}):
            limpar_campos_partida(self.campos)
            self.atualizar()
            info(self, f"Jogo {numero} da WL {self.semana} registrado!")


class HistoricoWL(ctk.CTkFrame):
    COLUNAS = ["WL", "Jogos", "V", "D", "% Vit.", "Posse", "Gols F", "Gols S",
               "Prec. fin."]

    def __init__(self, pagina, app):
        super().__init__(pagina, fg_color="transparent")
        self.pagina, self.app = pagina, app
        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.pack(fill="x", pady=(0, 10))
        botao_contorno(barra, "←  Voltar", pagina.voltar, 110, 34, 13).pack(side="left")
        rotulo(barra, "Histórico de Weekend Leagues", tam=28).pack(side="left", padx=20)
        card = painel(self)
        card.pack(fill="both", expand=True)
        self.lista = lista_rolavel(card)
        self.lista.pack(fill="both", expand=True, padx=16, pady=16)

    def atualizar(self):
        lista = self.lista
        limpar(lista)
        semanas, erro = self.app.consultar("S2", db.listar_semanas)
        if erro:
            return mensagem(lista, erro, True)
        if not semanas:
            return mensagem(lista, "Nenhuma WL registrada ainda.")
        resumos, erro = self.app.consultar("R2", db.resumo_todas_semanas)
        if erro:
            mensagem(lista, erro, True)
        por_semana = {r[0]: r for r in resumos or []}

        for col, texto in enumerate(self.COLUNAS + ["", ""]):
            lista.grid_columnconfigure(col, weight=1)
            rotulo(lista, texto, tam=14).grid(row=0, column=col, pady=6)
        for i, semana in enumerate(sorted(semanas, reverse=True), start=1):
            r = por_semana.get(semana)
            if r:
                _s, pct, posse, _mf, _ms, prec, ts, tf, jogos, v, d = r
                valores = [jogos, num(v), num(d), f"{num(pct, 1)}%", f"{num(posse, 1)}%",
                           num(tf), num(ts), f"{num(prec, 1)}%"]
            else:
                valores = [0, 0, 0, "—", "—", 0, 0, "—"]
            rotulo(lista, f"WL {semana}", tam=15).grid(row=i, column=0, pady=4)
            for col, valor in enumerate(valores, start=1):
                cor = VERDE if col == 2 else VERMELHO if col == 3 else BRANCO
                rotulo(lista, str(valor), cor=cor, tam=14,
                       negrito=col in (2, 3)).grid(row=i, column=col, pady=4)
            botao_contorno(lista, "Abrir", lambda s=semana: self.pagina.abrir_semana(s),
                           80, 28).grid(row=i, column=len(self.COLUNAS), padx=4)
            botao_vermelho(lista, "🗑", lambda s=semana: self.excluir(s), 40,
                           28).grid(row=i, column=len(self.COLUNAS) + 1, padx=4)

    def excluir(self, semana):
        if not confirmar(self, f"Excluir a WL {semana}?\n\nTodas as partidas e "
                               "estatísticas dela também serão apagadas."):
            return
        if self.app.acao(db.excluir_semana, semana, codigo="S3"):
            self.atualizar()


class CardValor(ctk.CTkFrame):
    def __init__(self, master, titulo, tam_valor=34):
        super().__init__(master, fg_color=PAINEL, border_color=OURO, border_width=2,
                         corner_radius=14)
        self.titulo = rotulo(self, titulo, tam=16)
        self.titulo.place(relx=0.5, rely=0.25, anchor="center")
        self.valor = rotulo(self, "—", cor=BRANCO, tam=tam_valor)
        self.valor.place(relx=0.5, rely=0.62, anchor="center")

    def set(self, texto, cor=BRANCO):
        self.valor.configure(text=texto, text_color=cor)


class CardResultado(ctk.CTkFrame):
    def __init__(self, master, titulo):
        super().__init__(master, fg_color=PAINEL, border_color=OURO, border_width=2,
                         corner_radius=14)
        rotulo(self, titulo, tam=16).place(relx=0.5, rely=0.25, anchor="center")
        placar = ctk.CTkFrame(self, fg_color="transparent")
        placar.place(relx=0.5, rely=0.58, anchor="center")
        self.v = rotulo(placar, "0V", cor=VERDE, tam=34)
        self.v.pack(side="left")
        rotulo(placar, " - ", cor=BRANCO, tam=34).pack(side="left")
        self.d = rotulo(placar, "0D", cor=VERMELHO, tam=34)
        self.d.pack(side="left")
        self.legenda = rotulo(self, "", cor=CINZA, tam=13, negrito=False, italico=True)
        self.legenda.place(relx=0.5, rely=0.82, anchor="center")

    def set(self, linhas, erro=None):
        if erro:
            self.v.configure(text="")
            self.d.configure(text="")
            self.legenda.configure(text=erro.splitlines()[0], text_color=AVISO)
            return
        if not linhas:
            self.v.configure(text="0V")
            self.d.configure(text="0D")
            self.legenda.configure(text="Nenhuma WL com partidas", text_color=CINZA)
            return
        _s, _j, v, d, pct = linhas[0]
        self.v.configure(text=f"{num(v)}V")
        self.d.configure(text=f"{num(d)}D")
        semanas = ", ".join(f"WL {l[0]}" for l in linhas)
        self.legenda.configure(text=f"{semanas}  ·  {num(pct, 1)}%", text_color=CINZA)


class PaginaEstatisticas(Pagina):
    def __init__(self, master, app):
        super().__init__(master, app)
        self.grid_columnconfigure(0, weight=2, uniform="e")
        for c in (1, 2, 3, 4):
            self.grid_columnconfigure(c, weight=1, uniform="e")
        for r in range(3):
            self.grid_rowconfigure(r, weight=1, uniform="l")

        def pos(widget, row, col, colspan=1):
            widget.grid(row=row, column=col, columnspan=colspan, sticky="nsew",
                        padx=8, pady=8)
            return widget

        time = ctk.CTkFrame(self, fg_color=PAINEL, border_color=OURO, border_width=2,
                            corner_radius=14)
        pos(time, 0, 0)
        rotulo(time, "Seu Time", tam=16).place(relx=0.5, rely=0.2, anchor="center")
        self.label_time = rotulo(time, "—", cor=BRANCO, tam=28)
        self.label_time.place(relx=0.5, rely=0.5, anchor="center")
        self.combo_filtro = caixa(time, ["Todas as WLs"], 170,
                                  comando=lambda _v: self.atualizar_numeros())
        self.combo_filtro.set("Todas as WLs")
        self.combo_filtro.place(relx=0.5, rely=0.8, anchor="center")

        self.c_pct = pos(CardValor(self, "Porcentagem de Vitórias", 38), 0, 1, 2)
        self.c_posse = pos(CardValor(self, "Média de Posse de Bola", 38), 0, 3, 2)
        self.c_melhor = pos(CardResultado(self, "Melhor Resultado WL"), 1, 0)
        self.c_feitos = pos(CardValor(self, "Gols Feitos"), 1, 1)
        self.c_jogos = pos(CardValor(self, "Partidas Jogadas"), 1, 2)
        self.c_med_f = pos(CardValor(self, "Méd. Gols Feitos"), 1, 3)
        self.c_med_s = pos(CardValor(self, "Méd. Gols Sofridos"), 1, 4)
        self.c_pior = pos(CardResultado(self, "Pior Resultado WL"), 2, 0)
        self.c_sofridos = pos(CardValor(self, "Gols Sofridos"), 2, 1)
        self.c_saldo = pos(CardValor(self, "Saldo de Gols"), 2, 2)
        self.c_prec = pos(CardValor(self, "Prec. Finalização"), 2, 3)
        self.c_wls = pos(CardValor(self, "WLs Jogadas"), 2, 4)
        self.label_erro = rotulo(self, "", cor=AVISO, tam=12, negrito=False)
        self.label_erro.grid(row=3, column=0, columnspan=5, sticky="w", padx=8)

    def atualizar(self):
        self.label_time.configure(text=self.app.time[0] if self.app.time else "—")
        semanas, _ = self.app.consultar("S2", db.listar_semanas)
        valores = ["Todas as WLs"] + [f"WL {s}" for s in sorted(semanas or [],
                                                                 reverse=True)]
        atual = self.combo_filtro.get()
        self.combo_filtro.configure(values=valores)
        self.combo_filtro.set(atual if atual in valores else "Todas as WLs")

        melhor, erro = self.app.consultar("R8", db.melhor_semana)
        self.c_melhor.set(melhor, erro)
        pior, erro = self.app.consultar("R9", db.pior_semana)
        self.c_pior.set(pior, erro)
        self.atualizar_numeros()

    def atualizar_numeros(self):
        filtro = self.combo_filtro.get()
        if filtro == "Todas as WLs":
            linha, erro = self.app.consultar("R3", db.resumo_geral)
            todas, _ = self.app.consultar("R2", db.resumo_todas_semanas)
            wls = len(todas or [])
        else:
            linha, erro = self.app.consultar("R1", db.resumo_semana,
                                             int(filtro.split()[1]))
            wls = 1 if linha else 0
        self.label_erro.configure(text=erro or "")

        _n, pct, posse, mf, ms, prec, ts, tf, jogos, _v, _d = linha or (None,) * 11
        pct, posse, prec = float(pct or 0), float(posse or 0), float(prec or 0)
        mf, ms = float(mf or 0), float(ms or 0)
        saldo = int(tf or 0) - int(ts or 0)
        self.c_pct.set(f"{num(pct, 1)}%", VERDE if pct >= 50 else LARANJA)
        self.c_posse.set(f"{num(posse, 1)}%", VERDE if posse >= 50 else LARANJA)
        self.c_feitos.set(num(tf))
        self.c_sofridos.set(num(ts))
        self.c_jogos.set(num(jogos))
        self.c_med_f.set(num(mf, 2), VERDE if jogos and mf >= ms else LARANJA)
        self.c_med_s.set(num(ms, 2), VERDE if ms <= mf else LARANJA)
        self.c_saldo.set(f"{saldo:+d}" if saldo else "0",
                         VERDE if saldo >= 0 else VERMELHO)
        self.c_prec.set(f"{num(prec, 1)}%", VERDE if prec >= 50 else LARANJA)
        self.c_wls.set(str(wls))


class PaginaEvolucao(Pagina):
    ORDENS = ["Nota", "Gols", "Assist.", "G+A/jogo", "Jogos"]

    def __init__(self, master, app):
        super().__init__(master, app)
        self.grid_columnconfigure(0, weight=3, uniform="v")
        self.grid_columnconfigure(1, weight=2, uniform="v")
        self.grid_rowconfigure(0, weight=1)
        self.dados_semanas = []
        self.erro_semanas = None
        self.modo_tabela = False

        esq = painel(self)
        esq.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        topo = ctk.CTkFrame(esq, fg_color="transparent")
        topo.pack(fill="x", padx=18, pady=(14, 4))
        rotulo(topo, "📈  Evolução por Weekend League", tam=22).pack(side="left")
        self.btn_modo = botao_contorno(topo, "▦  Ver como tabela", self.alternar_modo,
                                       170, 30)
        self.btn_modo.pack(side="right")

        self.frame_graficos = ctk.CTkFrame(esq, fg_color="transparent")
        rotulo(self.frame_graficos, "Vitórias e derrotas em cada WL", cor=BRANCO,
               tam=15).pack(anchor="w", padx=18)
        self.cv_vitorias = tk.Canvas(self.frame_graficos, bg=PAINEL,
                                     highlightthickness=0)
        self.cv_vitorias.pack(fill="both", expand=True, padx=18, pady=(4, 10))
        linha = ctk.CTkFrame(self.frame_graficos, fg_color="transparent")
        linha.pack(fill="x", padx=18)
        rotulo(linha, "Gols feitos e sofridos em cada WL", cor=BRANCO,
               tam=15).pack(side="left")
        self.chips_gols = chips(linha, ["Totais", "Média/jogo"],
                                comando=lambda _v: self.desenhar())
        self.chips_gols.pack(side="right")
        self.cv_gols = tk.Canvas(self.frame_graficos, bg=PAINEL, highlightthickness=0)
        self.cv_gols.pack(fill="both", expand=True, padx=18, pady=(4, 16))
        for cv in (self.cv_vitorias, self.cv_gols):
            cv.bind("<Configure>", lambda _e: self.desenhar())
        self.frame_graficos.pack(fill="both", expand=True, padx=3, pady=(0, 3))

        self.frame_tabela = lista_rolavel(esq)

        dir_ = painel(self)
        dir_.grid(row=0, column=1, sticky="nsew")
        rotulo(dir_, "🏅  Jogadores em todas as WLs", tam=22).pack(pady=(14, 4))
        self.chips_ordem = chips(dir_, self.ORDENS,
                                 comando=lambda _v: self.atualizar_jogadores())
        self.chips_ordem.pack()
        cab = ctk.CTkFrame(dir_, fg_color="transparent")
        cab.pack(fill="x", padx=26, pady=(12, 0))
        self._colunas(cab, ["JOGADOR", "J", "G", "A", "NOTA", "G+A/J"], TXT_OURO, 12)
        self.lista_jogadores = lista_rolavel(dir_)
        self.lista_jogadores.pack(fill="both", expand=True, padx=12, pady=(4, 14))

    @staticmethod
    def _colunas(frame, valores, cor, tam, negrito_primeira=True):
        frame.grid_columnconfigure(0, weight=1)
        for col, valor in enumerate(valores):
            if col:
                frame.grid_columnconfigure(col, minsize=58)
            rotulo(frame, str(valor), cor=cor, tam=tam,
                   negrito=(col == 0 and negrito_primeira) or cor == TXT_OURO).grid(
                row=0, column=col, sticky="w" if col == 0 else "", padx=4, pady=4)

    def atualizar(self):
        self.dados_semanas, self.erro_semanas = self.app.consultar(
            "R2", db.resumo_todas_semanas)
        self.dados_semanas = self.dados_semanas or []
        self.desenhar()
        self.preencher_tabela()
        self.atualizar_jogadores()

    def alternar_modo(self):
        self.modo_tabela = not self.modo_tabela
        if self.modo_tabela:
            self.frame_graficos.pack_forget()
            self.frame_tabela.pack(fill="both", expand=True, padx=18, pady=(4, 16))
            self.btn_modo.configure(text="📊  Ver como gráfico")
        else:
            self.frame_tabela.pack_forget()
            self.frame_graficos.pack(fill="both", expand=True, padx=3, pady=(0, 3))
            self.btn_modo.configure(text="▦  Ver como tabela")
            self.after(50, self.desenhar)

    def desenhar(self):
        if self.erro_semanas:
            for cv in (self.cv_vitorias, self.cv_gols):
                cv.delete("all")
                cv.create_text(cv.winfo_width() / 2, cv.winfo_height() / 2,
                               text=self.erro_semanas, fill=AVISO, width=500,
                               font=("Arial", 12))
            return
        dados = self.dados_semanas
        rotulos = [f"WL {r[0]}" for r in dados]
        desenhar_barras(self.cv_vitorias, rotulos,
                        [("Vitórias", [r[9] for r in dados], VERDE),
                         ("Derrotas", [r[10] for r in dados], VERMELHO)])
        if self.chips_gols.get() == "Totais":
            series = [("Feitos", [r[7] for r in dados], VERDE),
                      ("Sofridos", [r[6] for r in dados], LARANJA)]
            casas = 0
        else:
            series = [("Feitos/jogo", [r[3] for r in dados], VERDE),
                      ("Sofridos/jogo", [r[4] for r in dados], LARANJA)]
            casas = 2
        desenhar_barras(self.cv_gols, rotulos, series, casas)

    def preencher_tabela(self):
        tabela = self.frame_tabela
        limpar(tabela)
        if self.erro_semanas:
            return mensagem(tabela, self.erro_semanas, True)
        if not self.dados_semanas:
            return mensagem(tabela, "Nenhuma WL com partidas ainda.")
        cab = ["WL", "Jogos", "V", "D", "% Vit.", "Posse", "GF/j", "GS/j", "Prec.",
               "GF", "GS"]
        for col, texto in enumerate(cab):
            tabela.grid_columnconfigure(col, weight=1)
            rotulo(tabela, texto, tam=13).grid(row=0, column=col, pady=5)
        for i, r in enumerate(self.dados_semanas, start=1):
            s, pct, posse, mf, ms, prec, ts, tf, jogos, v, d = r
            valores = [f"WL {s}", jogos, num(v), num(d), f"{num(pct, 1)}%",
                       f"{num(posse, 1)}%", num(mf, 2), num(ms, 2), f"{num(prec, 1)}%",
                       num(tf), num(ts)]
            for col, valor in enumerate(valores):
                cor = TXT_OURO if col == 0 else VERDE if col == 2 else \
                    VERMELHO if col == 3 else BRANCO
                rotulo(tabela, str(valor), cor=cor, tam=13,
                       negrito=col in (0, 2, 3)).grid(row=i, column=col, pady=3)

    def atualizar_jogadores(self):
        lista = self.lista_jogadores
        limpar(lista)
        ordem = self.chips_ordem.get()
        if ordem == "Nota":
            linhas, erro = self.app.consultar("R6", db.ranking_notas, 1)
        elif ordem == "Assist.":
            linhas, erro = self.app.consultar("R5", db.ranking_assistencias)
        else:
            linhas, erro = self.app.consultar("R4", db.ranking_artilheiros)
        if erro:
            return mensagem(lista, erro, True)
        if not linhas:
            return mensagem(lista, "Nenhum jogador com partidas registradas ainda.")

        def ga_por_jogo(l):
            return (float(l[3]) + float(l[4])) / l[2] if l[2] else 0.0

        if ordem == "G+A/jogo":
            linhas = sorted(linhas, key=ga_por_jogo, reverse=True)
        elif ordem == "Jogos":
            linhas = sorted(linhas, key=lambda l: l[2], reverse=True)

        for linha in linhas:
            nome, posicao, partidas, gols, assist, nota = linha
            row = ctk.CTkFrame(lista, fg_color=BG, corner_radius=6)
            row.pack(fill="x", pady=2)
            self._colunas(row, [f"{nome} ({posicao})", partidas, num(gols), num(assist),
                                nota_txt(nota), num(ga_por_jogo(linha), 2)], BRANCO, 13)
            clicavel(row, lambda n=nome: self.app.abrir_jogador_por_nome(n))


class App(ctk.CTk):
    PAGINAS = [("Cadastro", PaginaCadastro), ("Meu Time", PaginaMeuTime),
               ("Weekend League", PaginaWL), ("Estatísticas", PaginaEstatisticas),
               ("Evolução", PaginaEvolucao)]

    def __init__(self):
        super().__init__()
        self.title("FUT SCOREMATCH - Contador Weekend League")
        self.configure(fg_color=BG)
        aplicar_icone(self)
        self.state("zoomed")
        self.update_idletasks()
        self.attributes("-fullscreen", True)
        self.bind("<Escape>", self.sair_fullscreen)
        self.protocol("WM_DELETE_WINDOW", self.fechar_aplicativo)

        self.time = None
        self.erro_time = None
        self.jogadores = []
        self.erro_jogadores = None
        self.pagina_atual = None

        self.construir_topo()
        conteudo = ctk.CTkFrame(self, fg_color="transparent")
        conteudo.pack(fill="both", expand=True, padx=28, pady=(4, 24))
        self.paginas = {nome: classe(conteudo, self) for nome, classe in self.PAGINAS}

        self.after(200, self.iniciar)

    def criar_logo(self, master, tamanho=58):
        if logo_existe() and Image is not None:
            try:
                with Image.open(CAMINHO_LOGO) as ico:
                    tamanhos = ico.info.get("sizes")
                    if tamanhos:
                        ico.size = max(tamanhos)
                    imagem = ico.convert("RGBA")
                self.imagem_logo = ctk.CTkImage(imagem, size=(tamanho, tamanho))
                return ctk.CTkLabel(master, text="", image=self.imagem_logo)
            except Exception as e:
                print(f"Não foi possível abrir {CAMINHO_LOGO}: {e}")

        logo = tk.Canvas(master, width=54, height=54, bg=BG, highlightthickness=0)
        logo.create_oval(3, 3, 51, 51, outline=OURO, width=3, fill="#8A6A00")
        logo.create_oval(9, 9, 45, 45, outline="#5A4500", width=1)
        logo.create_text(27, 27, text="WL", fill="#2A1A00", font=("Arial", 15, "bold"))
        return logo

    def construir_topo(self):
        topo = ctk.CTkFrame(self, fg_color="transparent")
        topo.pack(fill="x", padx=28, pady=(18, 0))

        marca = ctk.CTkFrame(topo, fg_color="transparent")
        marca.pack(side="left")
        self.criar_logo(marca).pack(side="left")
        rotulo(marca, "FUT SCOREMATCH", tam=24).pack(side="left", padx=(8, 0))

        botao_sair = ctk.CTkButton(topo, text="✕  Sair", width=120, height=44,
                                   font=F(17), fg_color=SAIR, hover_color=SAIR_HOVER,
                                   text_color=BRANCO, border_color="#FF8A80",
                                   border_width=2, corner_radius=4,
                                   command=self.fechar_aplicativo)
        botao_sair.pack(side="right")

        nav = ctk.CTkFrame(topo, fg_color="transparent")
        nav.pack(side="left", expand=True)
        self.botoes_nav = {}
        for nome, _classe in self.PAGINAS:
            b = ctk.CTkButton(nav, text=nome, width=190, height=44, font=F(17),
                              fg_color=NAV, hover_color=NAV_HOVER, text_color=BRANCO,
                              border_color=OURO, border_width=2, corner_radius=4,
                              command=lambda n=nome: self.mostrar(n))
            b.pack(side="left", padx=10)
            self.botoes_nav[nome] = b

        rodape = ctk.CTkFrame(self, fg_color="transparent")
        rodape.pack(fill="x", padx=28)
        ctk.CTkButton(rodape, text="🔄 Recarregar", width=90, height=20, font=F(11, False),
                      fg_color="transparent", hover_color=NAV, text_color=BRANCO,
                      command=self.iniciar).pack(side="right")
        self.label_status = rotulo(rodape, "Conectando...", cor=BRANCO, tam=11,
                                   negrito=False)
        self.label_status.pack(side="right", padx=10)
        rotulo(rodape, "ESC: sair da tela cheia", cor=CINZA, tam=11,
               negrito=False).pack(side="right", padx=10)

    def mostrar(self, nome):
        for n, b in self.botoes_nav.items():
            b.configure(fg_color=NAV_SEL if n == nome else NAV)
        for pagina in self.paginas.values():
            pagina.pack_forget()
        self.pagina_atual = self.paginas[nome]
        self.pagina_atual.pack(fill="both", expand=True)
        self.pagina_atual.atualizar()

    def sair_fullscreen(self, _event=None):
        self.attributes("-fullscreen", False)
        self.state("normal")
        self.geometry("1366x800")

    def fechar_aplicativo(self):
        self.quit()
        self.destroy()

    def iniciar(self):
        try:
            db.iniciar_banco()
            self.label_status.configure(text="● Conectado ao MySQL", text_color=VERDE)
        except Exception as e:
            texto = descrever_erro(e)
            self.label_status.configure(text=texto.splitlines()[0], text_color=AVISO)
            messagebox.showwarning("Banco de dados", texto, parent=self)
        self.atualizar_time()
        self.carregar_jogadores()
        if self.pagina_atual is None:
            self.mostrar("Meu Time" if self.time else "Cadastro")
        else:
            self.pagina_atual.atualizar()

    def atualizar_time(self):
        self.time, self.erro_time = self.consultar("T2", db.buscar_time)

    def carregar_jogadores(self):
        jogadores, self.erro_jogadores = self.consultar("J2", db.listar_jogadores)
        self.jogadores = jogadores or []

    def consultar(self, codigo, funcao, *args):
        try:
            return funcao(*args), None
        except Exception as e:
            return None, descrever_erro(e, codigo)

    def acao(self, funcao, *args, codigo=None, mensagens=None, parent=None) -> bool:
        try:
            funcao(*args)
            return True
        except Exception as e:
            errno = getattr(e, "errno", None)
            texto = mensagens[errno] if mensagens and errno in mensagens \
                else descrever_erro(e, codigo)
            erro_msg(parent or self, texto)
            return False

    def exigir_time(self, parent):
        if not self.time:
            aviso(parent, "Cadastre o seu time primeiro (aba Cadastro: escolha a "
                          "formação, dê um nome e confirme).")
            return None
        return self.time[0]

    def abrir_jogador(self, linha):
        PopupJogador(self, linha, self.depois_de_mudar_jogador)

    def abrir_jogador_por_nome(self, nome):
        self.carregar_jogadores()
        for linha in self.jogadores:
            if linha[1] == nome:
                return self.abrir_jogador(linha)
        aviso(self, f"Jogador '{nome}' não encontrado.")

    def depois_de_mudar_jogador(self):
        self.carregar_jogadores()
        if self.pagina_atual:
            self.pagina_atual.atualizar()


if __name__ == "__main__":
    app = App()
    app.mainloop()
