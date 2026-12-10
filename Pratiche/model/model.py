from Pratiche.database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._lista_fasi = None
        self._dizionario_fasi = None
        self._grafo = None


    def creaGrafo(self, x):

        self._lista_fasi = DAO.getAllFasi()
        for fase in self._lista_fasi:
            self._dizionario_fasi[fase.id_fase] = fase

        self._grafo = nx.DiGraph()

        lista_nodi = DAO.getNodi(x, self._dizionario_fasi)

        self._grafo.add_nodes_from(lista_nodi)

        lista_archi = DAO.getArchi()
        for arco in lista_archi:
            id_u = arco[0]
            u = self._dizionario_fasi[id_u]
            id_v = arco[1]
            v = self._dizionario_fasi[id_v]
            weight = arco[2]

        self._grafo.add_edge(u, v, weight=weight) #???

