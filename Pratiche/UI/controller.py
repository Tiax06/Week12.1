import flet as ft
import mysql.connector

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_analizzaProcesso(self, e):
        x = self._view.txtNumUfficiMinimo.value
        grafo = self._model.creaGrafo(int(x))

        #popolo la dropdown
        self.popola_dropdown(self._view.ddFasePartenza, self._model._lista_fasi)
        self._view.ddFasePartenza.disabled = False

        #??? altre due cose

        self._view.btnFasiSuccessive.disabled = False
        self._view.btnCercaIter.disabled = False

        #??? un'altra cosa

        self._view.update_page()


    def popola_dropdown(self, dd, lista):
        for el in lista:
            option = ft.dropdown.Option(key = str(el.id_fase), text= str(el))
            dd.options.append(option)

    def handle_fasiSuccessive(self, e):

        id_fase_partenza = self._view.ddFasePartenza.value
        fase_partenza = self._model._dizionario_fasi[id_fase_partenza]

        vicini = self._model._grafo.neighbors(fase_partenza)
        for vicino in vicini:


    def handle_cercaIter(self, e):
        pass