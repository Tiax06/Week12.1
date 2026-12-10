from dataclasses import dataclass

#non usata in questa soluzione
@dataclass
class Transizione:
    id_fase_origine: int
    id_fase_destinazione: int
    tempo_max : int
