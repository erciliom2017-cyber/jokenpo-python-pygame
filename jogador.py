import random

from jogada import Jogada


class Jogador:
    def __init__(self, nome: str):
        self.nome = nome
        self.pontuacao = 0

    def obter_pontuacao(self):
        return self.pontuacao

    def adicionar_ponto(self):
        self.pontuacao += 1

    def escolher_jogada(self):
        return random.choice(list(Jogada))