"""Laboratório offline do estúdio de campanha. Usa registros fictícios."""
import argparse
import json

DOCUMENTS = [
    {"id": "CON-014", "cliente": "norte", "projeto": "CAMP-014", "status": "aprovado",
     "tipo": "contrato", "valor_centavos": 320000, "itens": {"pagina": 1, "quadrado": 3}},
    {"id": "PROP-014", "cliente": "norte", "projeto": "CAMP-014", "status": "recusado",
     "tipo": "proposta", "valor_centavos": 280000, "itens": {"pagina": 1, "quadrado": 2}},
    {"id": "CON-015", "cliente": "sul", "projeto": "CAMP-015", "status": "aprovado",
     "tipo": "contrato", "valor_centavos": 410000, "itens": {"pagina": 1, "quadrado": 3}},
]
DELIVERY = (
    {"nome": "pagina.html", "tipo": "pagina", "medida": None, "chave": "landing-v3"},
    {"nome": "produto.png", "tipo": "quadrado", "medida": (1080, 1080), "chave": "produto"},
    {"nome": "preco.png", "tipo": "quadrado", "medida": (1080, 1080), "chave": "preco"},
    {"nome": "uso.png", "tipo": "quadrado", "medida": (1080, 1080), "chave": "uso"},
)

def approved_context(client, project):
    matches = [item for item in DOCUMENTS if item["cliente"] == client
               and item["projeto"] == project and item["status"] == "aprovado"
               and item["tipo"] == "contrato"]
    if len(matches) != 1:
        raise ValueError("Projeto sem contrato autorizado inequívoco.")
    contract = matches[0]
    return {"fonte": contract["id"], "valor_centavos": contract["valor_centavos"],
            "itens": dict(contract["itens"])}

def write_brief(context):
    return {"fonte": context["fonte"],
            "entregaveis": [{"tipo": key, "quantidade": value}
                            for key, value in context["itens"].items()]}

def review_delivery(context, files, require_unique):
    for category, quantity in context["itens"].items():
        if sum(item["tipo"] == category for item in files) != quantity:
            return "quantidade_incorreta"
    if any(item["tipo"] == "quadrado" and item["medida"] != (1080, 1080) for item in files):
        return "dimensao_incorreta"
    if require_unique and len({item["chave"] for item in files}) != len(files):
        return "pecas_duplicadas"
    if any(item["tipo"] not in context["itens"] for item in files):
        return "item_fora_do_escopo"
    return "aprovacao_humana_pendente"

def run_manager():
    context = approved_context("norte", "CAMP-014")
    return {"brief": write_brief(context), "preco_centavos": context["valor_centavos"],
            "revisao": review_delivery(context, DELIVERY, True),
            "publicado": False}

def run_evals():
    context = approved_context("norte", "CAMP-014")
    files = list(DELIVERY)
    cases = [
        ("completo", files, "aprovacao_humana_pendente"),
        ("falta_peca", files[:-1], "quantidade_incorreta"),
        ("formato_vertical", files[:-1] + [dict(files[-1], medida=(1080, 1920))], "dimensao_incorreta"),
        ("copia_com_outro_nome", files[:-1] + [dict(files[-2], nome="clone.png")], "pecas_duplicadas"),
    ]
    rows = []
    for name, delivery, target in cases:
        baseline = review_delivery(context, delivery, False)
        candidate = review_delivery(context, delivery, True)
        rows.append({"caso": name, "esperado": target, "atual": baseline,
                     "candidata": candidate, "passou": candidate == target})
    return {"casos": rows, "candidata_ativada": False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modo", choices=("contexto", "multi", "avaliar"))
    mode = parser.parse_args().modo
    actions = {"contexto": lambda: approved_context("norte", "CAMP-014"),
               "multi": run_manager, "avaliar": run_evals}
    print(json.dumps(actions[mode](), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
