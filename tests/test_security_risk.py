import unittest

from agent.security_risk import avaliar_risco


class TestAvaliacaoDeRisco(unittest.TestCase):
    def test_classifica_impacto_e_probabilidade_baixos(self):
        resultado = avaliar_risco(1, 1, "A falha requer acesso local e afeta um dado de teste.")

        self.assertEqual(resultado.pontuacao, 1)
        self.assertEqual(resultado.severidade, "baixa")

    def test_classifica_faixa_media_e_indica_prioridade(self):
        resultado = avaliar_risco(3, 2, "A exploração exige sessão, mas expõe dados pessoais.")

        self.assertEqual(resultado.pontuacao, 6)
        self.assertEqual(resultado.severidade, "média")
        self.assertEqual(resultado.prioridade, "P2 - priorizar no backlog")

    def test_classifica_risco_critico_com_justificativa(self):
        resultado = avaliar_risco(5, 4, "Falha remota sem autenticação em serviço exposto.")

        self.assertEqual(resultado.pontuacao, 20)
        self.assertEqual(resultado.severidade, "crítica")
        self.assertEqual(resultado.prioridade, "P0 - mitigação imediata")
        self.assertIn("sem autenticação", resultado.justificativa)

    def test_dados_ausentes_ou_sem_justificativa_nao_recebem_nota(self):
        sem_dados = avaliar_risco(None, 3, "Ainda não foi possível medir o impacto.")
        sem_justificativa = avaliar_risco(4, 3, " ")

        self.assertIsNone(sem_dados.pontuacao)
        self.assertEqual(sem_dados.severidade, "indeterminada")
        self.assertIsNone(sem_justificativa.pontuacao)
        self.assertEqual(sem_justificativa.severidade, "indeterminada")

    def test_impacto_nulo_e_informativo(self):
        resultado = avaliar_risco(0, 5, "Não foi demonstrado impacto de segurança.")

        self.assertEqual(resultado.pontuacao, 0)
        self.assertEqual(resultado.severidade, "informativa")

    def test_rejeita_escalas_invalidas(self):
        with self.assertRaises(ValueError):
            avaliar_risco(6, 2, "Justificativa")
        with self.assertRaises(ValueError):
            avaliar_risco(2, 0, "Justificativa")


if __name__ == "__main__":
    unittest.main()
