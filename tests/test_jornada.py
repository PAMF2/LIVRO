import unittest
from jornada import Evento, PLANOS, replay

class JornadaTests(unittest.TestCase):
    def test_routes_three_complete_journeys(self):
        for route,plan in PLANOS.items():
            inputs=[Evento(str(i),kind,source) for i,(kind,source,_) in enumerate(plan)]
            result=replay(route,inputs)
            self.assertIsNone(result["proxima_etapa"])
            self.assertEqual(len(result["eventos"]),5)
            self.assertFalse(result["efeitos_externos"])

    def test_blocks_unconfirmed_sale_and_conflicting_duplicate(self):
        first=Evento("1","captar","caderno-amostra-publica")
        self.assertEqual(replay("creator",[first,first])["proxima_etapa"],"qualificar")
        with self.assertRaises(ValueError):
            replay("creator",[first,Evento("2","vender","pagamento-pendente")])
        with self.assertRaises(ValueError):
            replay("creator",[first,Evento("1","captar","origem-alterada")])

if __name__ == "__main__":
    unittest.main()
