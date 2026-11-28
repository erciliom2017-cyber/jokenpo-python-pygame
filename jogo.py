from jogada import Jogada


class Jogo:
    def __init__(self, jogador1, jogador2):
        self.jogador1 = jogador1
        self.jogador2 = jogador2

    def jogar(self, jogada1=None, jogada2=None):
        if jogada1 is None:
            jogada1 = self.jogador1.escolher_jogada()
        if jogada2 is None:
            jogada2 = self.jogador2.escolher_jogada()

        if jogada1 == jogada2:
            return "Empate!"

        vitorias = {
            Jogada.PEDRA: Jogada.TESOURA,
            Jogada.PAPEL: Jogada.PEDRA,
            Jogada.TESOURA: Jogada.PAPEL,
        }

        if vitorias[jogada1] == jogada2:
            self.jogador1.adicionar_ponto()
            return f"{self.jogador1.nome} venceu!"

        self.jogador2.adicionar_ponto()
        return f"{self.jogador2.nome} venceu!"
