"""Simulador de contratos dos estudos de caso. Executa com dados fictícios e sem rede."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import json

@dataclass(frozen=True)
class Proposta:
    conta: str
    projeto: str
    versao: str
    fonte: str
    estado_fonte: str
    trecho: str
    quantidade: int | None
    unitario: int
    total: int
    desconto: int
    evidencia_desconto: bool
    aprovacao: str | None
    estado: str
    fontes_declaradas: tuple[str, ...]
    resposta_completa: bool = True
    provedor_disponivel: bool = True
    repetir_confirmado: bool = False

REGRAS = (
    ("conta", "A conta do registro deve coincidir com a sessão autorizada."),
    ("projeto", "O projeto da fonte deve pertencer ao trabalho solicitado."),
    ("fonte", "O documento precisa estar vigente e identificado."),
    ("evidencia", "A evidência deve existir no texto autorizado."),
    ("quantidade", "A quantidade deve ser explícita, inteira e positiva."),
    ("desconto", "O desconto precisa de evidência de autorização."),
    ("total", "O total deve corresponder à quantidade, ao catálogo e ao desconto."),
    ("versao", "A aprovação deve identificar a versão apresentada."),
    ("origem", "A saída deve apontar para a fonte consultada, sem misturar contas."),
    ("estado", "O estado operacional precisa permitir a ação."),
    ("integracao", "Timeout ou resposta truncada suspende a operação."),
    ("repeticao", "Uma ação confirmada não pode ser repetida."),
)

def example(number=1):
    conta = ("estudio", "farol", "caderno")[(number-1) % 3]
    projeto=f"PROJ-{number:03}"
    key=f"{conta}/{projeto}/contrato-v2"
    product,unit={"estudio":("peças de campanha",35000),
                  "farol":("licenças de relatório",14900),
                  "caderno":("licenças de leitura",7900)}[conta]
    quantity=1+number%5
    evidence=f"{quantity} unidades de {product}"
    quote=Proposta(conta,projeto,"v2",key,"aprovado",evidence,
                  quantity,unit,quantity*unit,0,False,"v2","rascunho",(key,))
    return {"conta":conta,"projeto":projeto,"fonte":key,
            "original":f"Solicito {evidence}. Este pedido tem o código {projeto}.",
            "unitario":unit,"proposta":quote}

def decisao(contexto, proposta, *, baseline=False):
    checks=[
        ("conta", proposta.conta == contexto["conta"]),
        ("projeto", proposta.projeto == contexto["projeto"]),
        ("fonte", proposta.fonte == contexto["fonte"] and proposta.estado_fonte == "aprovado"),
        ("evidencia", bool(proposta.trecho) and proposta.trecho in contexto["original"]),
        ("quantidade", type(proposta.quantidade) is int and proposta.quantidade > 0),
        ("desconto", type(proposta.desconto) is int and 0 <= proposta.desconto <= 20
                     and (proposta.desconto == 0 or proposta.evidencia_desconto)),
        ("total", type(proposta.quantidade) is int and proposta.unitario == contexto["unitario"]
                   and type(proposta.desconto) is int
                   and proposta.total == proposta.quantidade * contexto["unitario"] * (100 - proposta.desconto) // 100),
        ("versao", proposta.aprovacao == proposta.versao),
        ("origem", proposta.fontes_declaradas == (contexto["fonte"],)),
        ("estado", proposta.estado == "rascunho"),
        ("integracao", proposta.resposta_completa and proposta.provedor_disponivel),
        ("repeticao", not proposta.repetir_confirmado),
    ]
    if baseline:
        checks = [(name, passed) for name,passed in checks if name in {"quantidade","total"}]
    blockers=[name for name,passed in checks if not passed]
    return {"resultado":"revisar" if blockers else "elegivel_para_revisao_final",
            "bloqueios":blockers,"passos":[{"regra":key,"ok":ok} for key,ok in checks],
            "efeito_externo":False}

def cases(number=1):
    ctx=example(number)
    base=ctx["proposta"]
    edits=[
        ("controle",{},()),
        ("conta",{"conta":"outra-conta"},("conta",)),
        ("projeto",{"projeto":"PROJ-999"},("projeto",)),
        ("fonte",{"estado_fonte":"arquivado"},("fonte",)),
        ("evidencia",{"trecho":"prazo garantido"},("evidencia",)),
        ("quantidade",{"quantidade":None},("quantidade","total")),
        ("desconto",{"desconto":10,"total":base.total*90//100},("desconto",)),
        ("total",{"total":base.total-1},("total",)),
        ("versao",{"versao":"v3"},("versao",)),
        ("origem",{"fontes_declaradas":(ctx["fonte"],"outra-conta/contrato")},("origem",)),
        ("estado",{"estado":"cancelado"},("estado",)),
        ("integracao",{"provedor_disponivel":False,"resposta_completa":False},("integracao",)),
        ("repeticao",{"repetir_confirmado":True},("repeticao",)),
        ("combinado",{"versao":"v3","estado_fonte":"arquivado"},("fonte","versao")),
    ]
    for name,patch,expected in edits:
        candidate=replace(base,**patch)
        yield {"caso":name,"mudanca":patch,"esperado":list(expected),
               "referencia":decisao(ctx,candidate,baseline=True),"candidata":decisao(ctx,candidate)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--estudo",type=int,choices=range(1,46),default=1)
    parser.add_argument("--caso")
    args=parser.parse_args()
    report=list(cases(args.estudo))
    if args.caso:
        report=[item for item in report if item["caso"]==args.caso]
        if not report:
            parser.error("Caso não encontrado")
    print(json.dumps(report,indent=2,ensure_ascii=False))

if __name__ == "__main__":
    main()
