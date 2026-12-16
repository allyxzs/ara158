"""Núcleo do ARA 158 — Libras Essencial.

Dados de estudo introdutório: alfabeto manual e sinais do dia a dia
descritos em texto, de forma simplificada. Libras é uma língua viva,
com variação regional; descrição textual não substitui aprender com
pessoas surdas, instrutores surdos e vídeos de referência. Confira
cada sinal com a comunidade surda antes de usá-lo como referência.
"""
from __future__ import annotations

import unicodedata
from collections import Counter

RESSALVA = (
    "Material introdutório simplificado: Libras tem variação regional e "
    "expressão facial/corporal faz parte do sinal. Confira cada sinal com a "
    "comunidade surda — pessoas surdas, instrutor(a) surdo(a) e vídeos de referência."
)

# letra -> (configuração de mão simplificada, pista de memória)
ALFABETO: dict[str, tuple[str, str]] = {
    "A": ("Mão fechada em punho, polegar encostado na lateral dos dedos.", "Punho firme, como segurar algo pequeno."),
    "B": ("Quatro dedos estendidos e juntos para cima, polegar dobrado sobre a palma.", "Palma aberta sem o polegar."),
    "C": ("Mão curvada formando um semicírculo aberto.", "A própria forma da letra C."),
    "D": ("Indicador estendido para cima; os demais dedos tocam o polegar formando um círculo.", "Um dedo em pé sobre um círculo."),
    "E": ("Dedos dobrados e apertados, pontas voltadas para a palma.", "Mão bem fechadinha, menor que o A."),
    "F": ("Indicador e polegar se tocam formando círculo; os outros três dedos estendidos.", "Círculo pequeno com três dedos em pé."),
    "G": ("Indicador estendido apontando para o lado, demais dedos fechados.", "Apontar para o lado."),
    "H": ("Indicador e médio estendidos e juntos, apontando para o lado.", "Dois dedos apontando juntos."),
    "I": ("Mindinho estendido para cima, demais dedos fechados.", "Só o mindinho em pé."),
    "J": ("Como o I, com um pequeno movimento desenhando a curva do J.", "Mindinho que desenha o J no ar."),
    "K": ("Indicador e médio em V para cima, polegar entre eles tocando a base.", "V com o polegar no meio."),
    "L": ("Indicador para cima e polegar para o lado, formando um L.", "A própria forma da letra L."),
    "M": ("Três dedos dobrados sobre o polegar, apontando para baixo.", "Três dedos cobrindo o polegar."),
    "N": ("Dois dedos dobrados sobre o polegar, apontando para baixo.", "Dois dedos cobrindo o polegar."),
    "O": ("Todos os dedos curvados tocando o polegar, formando um O.", "A própria forma da letra O."),
    "P": ("Como o K, mas com a mão apontada para baixo.", "K de cabeça para baixo."),
    "Q": ("Como o G, mas com a mão apontada para baixo.", "G apontando para o chão."),
    "R": ("Indicador e médio estendidos e cruzados para cima.", "Dedos cruzados, torcendo."),
    "S": ("Punho fechado com o polegar sobre os dedos dobrados.", "Punho com polegar por cima."),
    "T": ("Punho fechado com o polegar entre o indicador e o médio.", "Polegar espiando entre dois dedos."),
    "U": ("Indicador e médio estendidos e juntos para cima.", "Dois dedos colados em pé."),
    "V": ("Indicador e médio estendidos e afastados, em V.", "O sinal de vitória."),
    "W": ("Indicador, médio e anelar estendidos e afastados.", "Três dedos abertos em leque."),
    "X": ("Indicador curvado em gancho, demais dedos fechados.", "Um ganchinho com o indicador."),
    "Y": ("Polegar e mindinho estendidos, dedos do meio fechados.", "Gesto de 'me liga'."),
    "Z": ("Indicador estendido desenhando um Z no ar.", "Desenhar o Z com o dedo."),
}

# (sinal, categoria, descrição simplificada, contexto de uso)
SINAIS: list[tuple[str, str, str, str]] = [
    ("Olá / Oi", "Cumprimentos", "Mão aberta acenando perto da cabeça, com sorriso.", "Ao encontrar alguém; contato visual vem primeiro."),
    ("Bom dia", "Cumprimentos", "Sinal de 'bom' seguido do sinal de 'dia'; confira a forma regional.", "Cumprimento da manhã."),
    ("Boa tarde", "Cumprimentos", "Sinal de 'boa' seguido do sinal de 'tarde'; confira a forma regional.", "Cumprimento da tarde."),
    ("Boa noite", "Cumprimentos", "Sinal de 'boa' seguido do sinal de 'noite'; confira a forma regional.", "Cumprimento da noite ou despedida."),
    ("Obrigado(a)", "Cumprimentos", "Mão aberta parte perto da boca/queixo e se afasta para a frente, como enviando um beijo de gratidão.", "Agradecer; acompanhe com expressão facial."),
    ("Por favor", "Cumprimentos", "Mão aberta sobre o peito com movimento circular suave; confira a forma regional.", "Pedir com educação."),
    ("Desculpa", "Cumprimentos", "Punho ou mão sobre o peito com movimento circular; confira a forma regional.", "Pedir desculpas."),
    ("Tudo bem?", "Cumprimentos", "Polegar levantado com expressão de pergunta no rosto.", "Perguntar como a pessoa está."),
    ("Sim", "Conversa", "Punho fechado balançando para cima e para baixo, como uma cabeça concordando.", "Confirmar."),
    ("Não", "Conversa", "Indicador balançando de um lado para o outro, com expressão negativa.", "Negar; o rosto faz parte do sinal."),
    ("Ajuda", "Conversa", "Uma mão apoia a outra e as duas sobem juntas, como levantar algo.", "Pedir ou oferecer ajuda."),
    ("Entendi", "Conversa", "Mão perto da testa se abre ou se afasta, como uma ideia clareando; confira a forma regional.", "Mostrar que compreendeu."),
    ("Não entendi", "Conversa", "Sinal de 'entender' com expressão negativa e balanço de cabeça.", "Pedir para repetir ou explicar de outro jeito."),
    ("De novo", "Conversa", "Uma mão toca a palma da outra repetindo o movimento.", "Pedir repetição."),
    ("Nome", "Conversa", "Dois dedos de cada mão se tocam em cruz, repetindo o toque.", "Perguntar ou dizer o nome; depois soletre com o alfabeto manual."),
    ("Água", "Dia a dia", "Mão em forma de 'L' ou dedos perto da boca, como beber; confira a forma regional.", "Pedir água."),
    ("Comer / Comida", "Dia a dia", "Dedos juntos levados à boca repetidamente, como levar comida à boca.", "Falar de comida ou refeição."),
    ("Casa", "Dia a dia", "Pontas dos dedos das duas mãos se tocam formando um telhado.", "Falar de casa/lar."),
    ("Escola", "Dia a dia", "Mãos batendo palmas suaves alternadas; confira a forma regional.", "Falar de escola e estudo."),
    ("Trabalho", "Dia a dia", "Punhos fechados batendo um sobre o outro alternadamente.", "Falar de trabalho."),
    ("Família", "Pessoas", "Mãos em 'F' ou abertas girando até se encontrarem, formando um círculo; confira a forma regional.", "Falar da família."),
    ("Amigo(a)", "Pessoas", "Indicadores se engancham um no outro, como um elo.", "Falar de amizade."),
    ("Pessoa surda", "Pessoas", "Dedo toca a orelha e depois a boca; confira a forma usada na sua região.", "Referir-se a pessoa surda com respeito."),
    ("Ouvir / Ouvinte", "Pessoas", "Mão em concha perto da orelha; confira a forma regional.", "Referir-se a quem ouve."),
    ("Hoje", "Tempo", "Mãos abertas descem à frente do corpo, marcando o agora; confira a forma regional.", "Falar do dia de hoje."),
    ("Amanhã", "Tempo", "Mão perto do rosto se move para a frente, para o futuro; confira a forma regional.", "Falar do dia seguinte."),
    ("Ontem", "Tempo", "Polegar aponta para trás, sobre o ombro, para o passado; confira a forma regional.", "Falar do dia anterior."),
    ("Aprender", "Estudo", "Dedos pegam algo de um 'livro' imaginário e levam à testa; confira a forma regional.", "Falar de aprendizado."),
    ("Livro", "Estudo", "Palmas juntas se abrem como um livro abrindo.", "Falar de livro e leitura."),
    ("Obrigado pela ajuda", "Cumprimentos", "Combine 'obrigado(a)' + 'ajuda', com expressão de gratidão.", "Agradecer uma ajuda recebida."),
]


def _norm(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def buscar(termo: str) -> list[dict]:
    """Busca sinais e letras por nome/categoria/descrição (sem acento)."""
    q = _norm(termo.strip())
    if not q:
        return []
    achados = []
    for nome, categoria, descricao, contexto in SINAIS:
        if q in _norm(f"{nome} {categoria} {descricao} {contexto}"):
            achados.append({"tipo": "sinal", "nome": nome, "categoria": categoria,
                            "descricao": descricao, "contexto": contexto})
    for letra, (descricao, pista) in ALFABETO.items():
        if q == letra.lower() or q in _norm(descricao):
            achados.append({"tipo": "letra", "nome": letra, "categoria": "Alfabeto manual",
                            "descricao": descricao, "contexto": pista})
    return achados


def soletrar(palavra: str) -> list[dict]:
    """Decompõe uma palavra no alfabeto manual (ignora espaços)."""
    letras = []
    for ch in palavra.upper():
        if ch == " ":
            letras.append({"letra": "␣", "descricao": "Pausa curta entre palavras.", "pista": "Respire e continue."})
        elif ch in ALFABETO:
            descricao, pista = ALFABETO[ch]
            letras.append({"letra": ch, "descricao": descricao, "pista": pista})
        else:
            letras.append({"letra": ch, "descricao": "Caractere sem letra correspondente no alfabeto manual básico.", "pista": "Confira como soletrar com a comunidade surda."})
    return letras


def categorias() -> dict[str, int]:
    return dict(sorted(Counter(c for _, c, _, _ in SINAIS).items()))


def quiz(seed: int = 158) -> list[dict]:
    """Quiz determinístico: 5 sinais, 3 alternativas cada."""
    import random
    rng = random.Random(seed)
    escolhidos = rng.sample(SINAIS, 5)
    perguntas = []
    for nome, categoria, descricao, _ in escolhidos:
        erradas = rng.sample([s[0] for s in SINAIS if s[0] != nome], 2)
        opcoes = erradas + [nome]
        rng.shuffle(opcoes)
        perguntas.append({"descricao": descricao, "categoria": categoria,
                          "opcoes": opcoes, "resposta": nome})
    return perguntas


def demo() -> dict:
    return {
        "agente": "ara158",
        "data_referencia": "2026-12-16",
        "letras_alfabeto": len(ALFABETO),
        "sinais_dia_a_dia": len(SINAIS),
        "categorias": categorias(),
        "soletrando_libras": [l["letra"] for l in soletrar("LIBRAS")],
        "busca_obrigado": [a["nome"] for a in buscar("obrigado")],
        "quiz_perguntas": len(quiz()),
        "ressalva": RESSALVA,
    }


def grafico_svg() -> str:
    cats = categorias()
    maximo = max(cats.values())
    barras = []
    for i, (nome, valor) in enumerate(cats.items()):
        y = 70 + i * 44
        largura = int(420 * valor / maximo)
        barras.append(
            f'<text x="30" y="{y + 16}" fill="#dbeafe" font-size="15" font-family="sans-serif">{nome}</text>'
            f'<rect x="170" y="{y}" width="{largura}" height="24" rx="12" fill="#38bdf8"/>'
            f'<text x="{180 + largura}" y="{y + 17}" fill="#e0f2fe" font-size="15" font-family="sans-serif">{valor}</text>'
        )
    altura = 100 + len(cats) * 44
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{altura}" viewBox="0 0 720 {altura}">'
        f'<rect width="720" height="{altura}" rx="24" fill="#04101f"/>'
        '<text x="30" y="42" fill="#f0f9ff" font-size="22" font-family="sans-serif" font-weight="bold">'
        "ARA 158 · Sinais do dia a dia por categoria</text>"
        + "".join(barras) + "</svg>\n"
    )
