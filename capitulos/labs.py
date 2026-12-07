"""Um laboratório offline para cada capítulo da edição de leitura."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from agentes_business import compare_revisions, train_toy, verify_example
from jornada import Evento, PLANOS, replay
from laboratorio_estudio import run_evals, run_manager
from local_operacao import rodar
from operacao import approve, quote, save_draft

def capacidade(pedidos, minutos_manual, minutos_revisao, corrigidos, minutos_correcao, manutencao):
    if not 0 <= corrigidos <= pedidos or min(pedidos, minutos_manual, minutos_revisao, minutos_correcao, manutencao) < 0:
        raise ValueError("Volume, minutos e correções precisam ser coerentes.")
    manual = pedidos * minutos_manual
    assistido = pedidos * minutos_revisao + corrigidos * minutos_correcao + manutencao
    return {"manual_min": manual, "assistido_min": assistido, "ganho_min": manual - assistido}

def proposta():
    fonte = "Preciso de 3 criativos."
    rascunho = quote(fonte, {"codigo": "CRIATIVO", "quantidade": 3, "evidencia": "3 criativos"})
    with TemporaryDirectory() as folder:
        db = Path(folder) / "estudio.sqlite"
        identificador = save_draft(db, "P-073", rascunho)
        approve(db, "P-073", identificador)
        try:
            approve(db, "P-074", identificador)
        except ValueError:
            revisao_exigida = True
        else:
            revisao_exigida = False
    return {"total_centavos": rascunho["total_centavos"], "aprovacao_local": True,
            "outro_projeto_rejeitado": revisao_exigida, "cliente_notificado": False}

def jornadas():
    return {
        name: replay(name, [Evento(f"{name}-{index}", kind, source)
                           for index, (kind, source, _) in enumerate(plan, 1)])
        for name, plan in PLANOS.items()
    }

def inferencia():
    # Respostas inventadas para a comparação de tempo apresentada no livro.
    candidates = [
        {"modelo": "A", "execucao_seg": 3, "revisao_seg": 50},
        {"modelo": "B", "execucao_seg": 12, "revisao_seg": 20},
    ]
    for candidate in candidates:
        candidate["total_seg"] = candidate["execucao_seg"] + candidate["revisao_seg"]
    return {"amostra": "ilustrativa", "candidatos": candidates,
            "menor_tempo": min(candidates, key=lambda item: item["total_seg"])["modelo"],
            "benchmark_ao_vivo": "python local_operacao.py benchmark --model MODELO_LOCAL --repetir 3"}

def release():
    report = run_evals()
    rule_comparison = compare_revisions()
    checks_ok = all(case["passou"] for case in report["casos"])
    return {"avaliacoes_ok": checks_ok, "candidata_elegivel": checks_ok and rule_comparison["elegivel_para_revisao"],
            "decisao": "aguardar_aprovacao_humana", "versao_promovida": False, "rollback": "ultima_aprovada"}

LABORATORIOS = {
    "01": lambda: {"piloto_4_correcoes": capacidade(20, 5, 2, 4, 6, 15),
                   "piloto_8_correcoes": capacidade(20, 5, 2, 8, 6, 15)},
    "02": proposta,
    "03": jornadas,
    "04": inferencia,
    "05": lambda: {route: rodar(route) for route in ("estudio", "saas", "creator")},
    "06": run_manager,
    "07": run_evals,
    "08": lambda: {"verificador": verify_example(), "comparacao": compare_revisions(), "treino_didatico": train_toy()},
    "09": release,
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capitulo", choices=tuple(LABORATORIOS))
    args = parser.parse_args()
    print(json.dumps(LABORATORIOS[args.capitulo](), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
