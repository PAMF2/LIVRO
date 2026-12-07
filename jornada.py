"""Simulação das passagens do negócio. Todos os eventos são fictícios."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True)
class Evento:
    id: str
    tipo: str
    fonte: str

PLANOS = {
    "estudio": (
        ("captar", "conteudo-campanha-06", "Registrar origem e promessa de aquisição."),
        ("qualificar", "briefing-norte", "Conferir oferta, prazo, insumos e responsável pelo aceite."),
        ("vender", "norte-contrato", "Conservar proposta aceita e a versão do catálogo."),
        ("entregar", "norte-manifesto-v1", "Conferir página e criativos antes de pedir o aceite."),
        ("acompanhar", "norte-aceite", "Avançar para revisão de campanha na data combinada."),
    ),
    "saas": (
        ("captar", "lp-relatorios-02", "Registrar de qual promessa o cadastro veio."),
        ("qualificar", "farol-cadastro", "Verificar o uso esperado e o conector disponível."),
        ("vender", "farol-assinatura-confirmada", "Registrar o evento de assinatura confirmada."),
        ("entregar", "farol-primeira-exportacao", "Medir ativação por evento de exportação."),
        ("acompanhar", "farol-ajuda", "Relacionar o chamado à versão aprovada da ajuda."),
    ),
    "creator": (
        ("captar", "caderno-amostra-publica", "Registrar tema, origem e pedido de leitura."),
        ("qualificar", "caderno-demonstracao", "Mostrar a amostra adequada e separar dúvidas comerciais."),
        ("vender", "caderno-pagamento-confirmado", "Conferir confirmação e ID de versão vendida."),
        ("entregar", "caderno-pdf-v12", "Entregar a versão prevista depois de revisar direitos."),
        ("acompanhar", "caderno-errata", "Classificar a dúvida com edição, ambiente e resposta."),
    ),
}

def replay(negocio, eventos):
    plano = PLANOS[negocio]
    estado = 0
    recebidos = {}
    trilha = []
    for evento in eventos:
        if evento.id in recebidos:
            if recebidos[evento.id] != evento:
                raise ValueError("O mesmo ID de evento chegou com conteúdo divergente.")
            continue
        if estado >= len(plano):
            raise ValueError("Jornada já finalizada.")
        esperado, origem, acao = plano[estado]
        if evento.tipo != esperado or evento.fonte != origem:
            raise ValueError(f"Etapa bloqueada. Esperava {esperado} com fonte {origem}.")
        recebidos[evento.id] = evento
        trilha.append({"estado": esperado, "fonte": origem, "acao_registrada": acao})
        estado += 1
    return {"negocio": negocio, "eventos": trilha,
            "proxima_etapa": plano[estado][0] if estado < len(plano) else None,
            "efeitos_externos": False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("negocio", choices=PLANOS)
    parser.add_argument("--ate", type=int, choices=range(1,6), default=5)
    args = parser.parse_args()
    eventos = [Evento(f"evt-{i}", tipo, fonte)
               for i,(tipo,fonte,_) in enumerate(PLANOS[args.negocio][:args.ate], 1)]
    print(json.dumps(replay(args.negocio,eventos),ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
