"""Laboratórios locais: índice com escopo, amostras operacionais e medição."""
from __future__ import annotations

import argparse
from contextlib import closing
from dataclasses import dataclass, asdict
import json
from pathlib import Path
import re
import sqlite3
import statistics
import time
import unicodedata
from urllib.request import Request, urlopen

@dataclass(frozen=True)
class Documento:
    id: str
    conta: str
    produto: str
    estado: str
    corpo: str

FONTES = (
    Documento("norte-contrato", "norte", "estudio", "aprovado", "Página e três criativos quadrados. Uma revisão."),
    Documento("norte-rascunho", "norte", "estudio", "rascunho", "Página e cinco criativos. Revisões ilimitadas."),
    Documento("sul-contrato", "sul", "estudio", "aprovado", "Página e cinco criativos. Duas revisões."),
    Documento("farol-ajuda", "farol", "saas", "aprovado", "A exportação CSV está disponível em Configurações."),
    Documento("farol-legado", "farol", "saas", "arquivado", "A exportação CSV está disponível na tela inicial."),
    Documento("caderno-licenca", "caderno", "creator", "aprovado", "O guia pertence ao Caderno. Imagens de clientes exigem autorização."),
)

def indexar(db, documentos):
    db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS fontes USING fts5(id UNINDEXED, conta UNINDEXED, "
               "produto UNINDEXED, estado UNINDEXED, corpo, tokenize='unicode61 remove_diacritics 2')")
    with db:
        db.execute("DELETE FROM fontes")
        db.executemany("INSERT INTO fontes VALUES (?, ?, ?, ?, ?)",
                       [tuple(asdict(documento).values()) for documento in documentos])

def consultar(db, conta, produto, consulta, limite=3):
    if not 1 <= limite <= 10:
        raise ValueError("Limite deve estar entre 1 e 10.")
    palavras = re.findall(r"[^\W_]+", unicodedata.normalize("NFC", consulta.lower()))[:8]
    if not palavras:
        return []
    expressao = " OR ".join(f'"{p}"' for p in palavras)
    rows = db.execute("SELECT id, corpo FROM fontes WHERE fontes MATCH ? "
                      "AND conta = ? AND produto = ? AND estado = 'aprovado' "
                      "ORDER BY bm25(fontes), id LIMIT ?",
                      (expressao, conta, produto, limite)).fetchall()
    return [{"fonte": source, "trecho": excerpt} for source, excerpt in rows]

def resposta(seg, entrada, fontes):
    if seg == "estudio":
        itens = entrada.get("itens", [])
        aceitos = {"pagina": 1, "quadrado": 3}
        faltas = {item: total - itens.count(item) for item, total in aceitos.items()
                  if itens.count(item) != total}
        extras = sorted(set(itens) - set(aceitos))
        return {"proximo": "revisar_entrega" if faltas or extras or not fontes else "aguardar_aceite",
                "diferencas": faltas, "extras": extras, "fontes": fontes}
    if seg == "saas":
        verified = entrada.get("titular_verificado") is True
        if not verified or entrada.get("tipo") != "exportacao" or not fontes:
            return {"proximo": "triagem_humana", "fontes": []}
        return {"proximo": "revisar_resposta", "fontes": fontes}
    if seg == "creator":
        materiais = entrada.get("materiais", [])
        bloqueios = [item["id"] for item in materiais if item.get("licenca_ok") is not True]
        return {"proximo": "revisar_direitos" if bloqueios or not fontes else "aguardar_edicao",
                "bloqueios": bloqueios, "fontes": fontes}
    raise ValueError("Escolha estudio, saas ou creator.")

CENARIOS = {
    "estudio": ("norte", "criativos", {"itens": ["pagina", "quadrado", "quadrado", "quadrado"]}),
    "saas": ("farol", "exportação CSV", {"tipo": "exportacao", "titular_verificado": True}),
    "creator": ("caderno", "imagens autorização", {"materiais": [
        {"id": "roteiro-proprio", "licenca_ok": True}, {"id": "foto-cliente", "licenca_ok": False}]}),
}

def rodar(seg, diretorio_db=None):
    conta, pesquisa, entrada = CENARIOS[seg]
    with closing(sqlite3.connect(diretorio_db or ":memory:")) as db:
        indexar(db, FONTES)
        origens = consultar(db, conta, seg, pesquisa)
    return resposta(seg, entrada, origens)

def inferir(modelo, texto):
    if modelo.endswith("cloud"):
        raise ValueError("Use um modelo local instalado.")
    payload = {"model": modelo, "stream": False, "format": "json", "messages": [
        {"role": "system", "content": 'Extraia quantidade em JSON {"quantidade": número ou null}. '
                                    "Use null quando o texto não informa uma quantidade."},
        {"role": "user", "content": texto}
    ]}
    request = Request("http://127.0.0.1:11434/api/chat", json.dumps(payload).encode(),
                      {"Content-Type": "application/json"})
    with urlopen(request, timeout=60) as response:
        result = json.load(response)
    data = json.loads(result["message"]["content"])
    quantity = data.get("quantidade")
    if quantity is not None and type(quantity) is not int:
        raise ValueError("Quantidade precisa ser inteira ou nula.")
    return quantity

def avaliar(modelo, repetir=3, backend=inferir):
    cases = [("Quero quatro páginas.", 4), ("Preciso de peças de campanha.", None),
             ("Faça 2 relatórios.", 2)]
    rows = []
    for rodada in range(repetir):
        for text, expected in cases:
            start = time.perf_counter()
            result = backend(modelo, text)
            rows.append({"rodada": rodada, "entrada": text, "esperado": expected,
                         "resultado": result, "ok": result == expected,
                         "ms": round((time.perf_counter() - start) * 1000, 2)})
    return {"modelo": modelo, "total": len(rows), "acertos": sum(item["ok"] for item in rows),
            "mediana_ms": statistics.median(row["ms"] for row in rows), "casos": rows}

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("modo", choices=("estudio", "saas", "creator", "benchmark"))
    cli.add_argument("--model", help="Nome do modelo local para benchmark.")
    cli.add_argument("--repetir", type=int, choices=range(1, 11), default=3)
    args = cli.parse_args()
    if args.modo == "benchmark" and not args.model:
        cli.error("benchmark requer --model")
    try:
        report = avaliar(args.model, args.repetir) if args.modo == "benchmark" else rodar(args.modo)
    except (OSError, ValueError, KeyError, sqlite3.Error) as exc:
        cli.exit(1, f"Execução interrompida ({exc}).\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
