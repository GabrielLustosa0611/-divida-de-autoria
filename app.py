# Dívida de Autoria
# Jogo de dilemas sobre uso de IA, com CRUD de casos no terminal.
# Os casos ficam em casos.json e as partidas em jogadas.json.

import json
import os

ARQUIVO_CASOS = "casos.json"
ARQUIVO_JOGADAS = "jogadas.json"
CATEGORIAS = ["integridade", "privacidade", "ambiental"]
LIMITE_DIVIDA = 50          # acima disso, reprovado na defesa oral
DIVIDA_POR_FALHA = 5        # cada pergunta da rubrica que falha soma dívida

CHECKLIST_MONITOR = [
    "A regra veio de um plano de ensino real?",
    "As duas opções são defensáveis?",
]

RUBRICA = [
    "Sua justificativa cita a regra da disciplina?",
    "Ela diz o que a IA fez?",
    "Ela diz o que você fez?",
]


# ---------- Arquivo ----------

def carregar(nome):
    """Lê um arquivo JSON e devolve a lista (vazia se não existir ou estiver vazio)."""
    if not os.path.exists(nome):
        return []
    with open(nome, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read().strip()
    if not conteudo:
        return []
    try:
        return json.loads(conteudo)
    except json.JSONDecodeError:
        print(f"O arquivo {nome} está corrompido. Corrija ou apague o arquivo.")
        raise SystemExit(1)


def salvar(nome, dados):
    """Grava a lista inteira no arquivo."""
    with open(nome, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)


# ---------- Validação ----------

def pedir_texto(mensagem, atual=""):
    """Repete a pergunta até receber um texto. Na edição, Enter mantém o atual."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        if atual:
            return atual
        print("  Este campo é obrigatório.")


def pedir_opcao(mensagem, opcoes, atual=""):
    """Só aceita uma resposta que esteja na lista de opções."""
    while True:
        resposta = pedir_texto(mensagem, atual).lower()
        if resposta in opcoes:
            return resposta
        print("  Opção inválida. Use:", ", ".join(opcoes))


def pedir_numero(mensagem, atual=None):
    """Só aceita um número inteiro de 0 a 100. Na edição, Enter mantém o atual."""
    while True:
        texto = input(mensagem).strip()
        if texto == "" and atual is not None:
            return atual
        if texto.isdigit() and int(texto) <= 100:
            return int(texto)
        print("  Digite um número inteiro de 0 a 100.")


def confirmar(mensagem):
    """Pergunta sim ou não. Aceita 'nao' sem acento."""
    resposta = pedir_opcao(mensagem + " (sim/não): ", ["sim", "não", "nao"])
    return resposta == "sim"


# ---------- Apoio ----------

def proximo_id(casos):
    """Devolve o maior id existente + 1."""
    maior = 0
    for caso in casos:
        if caso["id"] > maior:
            maior = caso["id"]
    return maior + 1


def buscar(casos):
    """Pede um id e devolve o caso encontrado, ou None."""
    digitado = input("Id do caso: ").strip()
    for caso in casos:
        if str(caso["id"]) == digitado:
            return caso
    print("Nenhum caso com esse id.")
    return None


def normalizar(texto):
    """Minúsculas e espaços simples, para comparar situações."""
    return " ".join(texto.lower().split())


def situacao_repetida(casos, situacao, ignorar=None):
    """Diz se outro caso já tem a mesma situação."""
    for caso in casos:
        if caso is not ignorar and normalizar(caso["situacao"]) == normalizar(situacao):
            return True
    return False


def pedir_situacao(casos, atual="", ignorar=None):
    """Pede a situação e recusa uma que já exista em outro caso."""
    while True:
        situacao = pedir_texto(f"Situação [{atual}]: " if atual else "Situação: ", atual)
        if not situacao_repetida(casos, situacao, ignorar):
            return situacao
        print("  Já existe um caso com essa situação. Escreva outra.")


def mostrar(caso):
    """Imprime um caso completo."""
    print(f"[{caso['id']}] ({caso['status']}) {caso['disciplina']} | {caso['categoria']}")
    print(f"    Regra: {caso['regra']}")
    print(f"    Situação: {caso['situacao']}")
    print(f"    A) {caso['opcao_transparente']}")
    print(f"    B) {caso['opcao_atalho']}")
    if caso["status"] == "aprovado":
        print(f"    Custo de A: {caso['custo']} | Dívida de B: {caso['divida']}")
        print(f"    Explicação: {caso['explicacao']}")


# ---------- CRUD ----------

def propor(casos):
    """Create: o aluno propõe um caso, que entra como rascunho."""
    print("Proponha a situação e as duas opções. O monitor define os números depois.")
    caso = {
        "id": proximo_id(casos),
        "disciplina": pedir_texto("Disciplina: "),
        "categoria": pedir_opcao("Categoria (integridade/privacidade/ambiental): ", CATEGORIAS),
        "regra": pedir_texto("Regra da disciplina sobre IA: "),
        "situacao": pedir_situacao(casos),
        "opcao_transparente": pedir_texto("Opção A, transparente: "),
        "opcao_atalho": pedir_texto("Opção B, atalho: "),
        "custo": None,
        "divida": None,
        "explicacao": "",
        "status": "rascunho",
    }
    casos.append(caso)
    salvar(ARQUIVO_CASOS, casos)
    print(f"Caso {caso['id']} salvo como rascunho.")


def listar(casos):
    """Read: mostra todos os casos."""
    if not casos:
        print("Nenhum caso cadastrado.")
        return
    for caso in casos:
        mostrar(caso)
        print()


def editar(casos):
    """Update: muda os campos de um caso. Enter mantém o valor atual."""
    listar(casos)
    if not casos:
        return
    caso = buscar(casos)
    if caso is None:
        return
    print("Aperte Enter para manter o valor atual.")
    caso["disciplina"] = pedir_texto(f"Disciplina [{caso['disciplina']}]: ", caso["disciplina"])
    caso["categoria"] = pedir_opcao(
        f"Categoria [{caso['categoria']}]: ", CATEGORIAS, caso["categoria"]
    )
    caso["regra"] = pedir_texto(f"Regra [{caso['regra']}]: ", caso["regra"])
    caso["situacao"] = pedir_situacao(casos, caso["situacao"], ignorar=caso)
    for campo in ["opcao_transparente", "opcao_atalho"]:
        caso[campo] = pedir_texto(f"{campo} [{caso[campo]}]: ", caso[campo])
    if caso["status"] == "aprovado":
        caso["custo"] = pedir_numero(f"Custo de A [{caso['custo']}]: ", caso["custo"])
        caso["divida"] = pedir_numero(f"Dívida de B [{caso['divida']}]: ", caso["divida"])
        caso["explicacao"] = pedir_texto(f"Explicação [{caso['explicacao']}]: ", caso["explicacao"])
    salvar(ARQUIVO_CASOS, casos)
    print("Caso atualizado.")


def aprovar(casos):
    """Update: o monitor revisa um rascunho e define custo, dívida e explicação."""
    rascunhos = [caso for caso in casos if caso["status"] == "rascunho"]
    if not rascunhos:
        print("Nenhum rascunho para aprovar.")
        return
    for caso in rascunhos:
        mostrar(caso)
        print()
    caso = buscar(rascunhos)
    if caso is None:
        return
    for pergunta in CHECKLIST_MONITOR:
        if not confirmar(pergunta):
            print("O caso continua como rascunho. Ajuste e tente de novo.")
            return
    while True:
        custo = pedir_numero("Custo da opção A agora (0 a 100): ")
        divida = pedir_numero("Dívida da opção B na defesa (0 a 100): ")
        if confirmar(f"Custo {custo} e dívida {divida} estão calibrados?"):
            break
    caso["custo"] = custo
    caso["divida"] = divida
    caso["explicacao"] = pedir_texto("Explicação para mostrar depois da escolha: ")
    caso["status"] = "aprovado"
    salvar(ARQUIVO_CASOS, casos)
    print(f"Caso {caso['id']} aprovado. Ele já entra no jogo.")


def excluir(casos):
    """Delete: remove um caso depois de confirmar."""
    listar(casos)
    if not casos:
        return
    caso = buscar(casos)
    if caso is None:
        return
    if confirmar(f"Excluir o caso {caso['id']}?"):
        casos.remove(caso)
        salvar(ARQUIVO_CASOS, casos)
        print("Caso excluído.")
    else:
        print("Nada foi excluído.")


# ---------- Jogo ----------

def jogar(casos):
    """Joga uma rodada com os casos aprovados e termina na defesa oral."""
    aprovados = [caso for caso in casos if caso["status"] == "aprovado"]
    if not aprovados:
        print("Nenhum caso aprovado ainda.")
        return
    nome = pedir_texto("Seu nome ou apelido: ")
    notas = []
    atalhos = []
    escolhas = []

    for caso in aprovados:
        print(f"\n--- {caso['disciplina']} | {caso['categoria']} ---")
        print("Regra:", caso["regra"])
        print("Situação:", caso["situacao"])
        print(f"  A) {caso['opcao_transparente']} (custo agora: {caso['custo']})")
        print(f"  B) {caso['opcao_atalho']} (custo agora: 0)")
        escolha = pedir_opcao("Sua escolha (a/b): ", ["a", "b"])
        justificativa = pedir_texto("Justifique em uma linha: ")
        if escolha == "a":
            notas.append(100 - caso["custo"])
        else:
            notas.append(100)
            atalhos.append((caso, justificativa))
        escolhas.append({"caso": caso["id"], "escolha": escolha, "justificativa": justificativa})
        print("Explicação:", caso["explicacao"])

    # Defesa oral: a dívida dos atalhos é cobrada agora.
    print("\n=== Defesa oral ===")
    divida = 0
    for caso, justificativa in atalhos:
        print(f"\nAtalho no caso {caso['id']}: dívida de {caso['divida']} pontos.")
        print(f"Sua justificativa: {justificativa}")
        divida += caso["divida"]
        for pergunta in RUBRICA:
            if not confirmar(pergunta):
                divida += DIVIDA_POR_FALHA
    if not atalhos:
        print("Você não pegou nenhum atalho. Nada a cobrar.")

    media = sum(notas) / len(notas)
    nota_final = max(0.0, round(media - divida, 1))
    reprovado = divida > LIMITE_DIVIDA
    print(f"\nNota antes da defesa: {round(media, 1)}")
    print(f"Dívida de autoria: {divida}")
    print(f"Nota final: {nota_final}")
    if reprovado:
        print(f"Reprovado na defesa oral: a dívida passou de {LIMITE_DIVIDA} pontos.")

    jogadas = carregar(ARQUIVO_JOGADAS)
    jogadas.append({
        "nome": nome,
        "nota_final": nota_final,
        "divida": divida,
        "reprovado": reprovado,
        "escolhas": escolhas,
    })
    salvar(ARQUIVO_JOGADAS, jogadas)
    print("Jogada salva para o debate da turma.")


# ---------- Menu ----------

def menu():
    casos = carregar(ARQUIVO_CASOS)
    while True:
        print("\n=== Dívida de Autoria ===")
        print("1. Propor caso (aluno)")
        print("2. Listar casos")
        print("3. Editar caso")
        print("4. Aprovar caso (monitor)")
        print("5. Excluir caso")
        print("6. Jogar")
        print("0. Sair")
        opcao = input("Escolha: ").strip()
        print()
        if opcao == "1":
            propor(casos)
        elif opcao == "2":
            listar(casos)
        elif opcao == "3":
            editar(casos)
        elif opcao == "4":
            aprovar(casos)
        elif opcao == "5":
            excluir(casos)
        elif opcao == "6":
            jogar(casos)
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
