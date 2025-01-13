import flet as ft
from UI.view import View
from model.modello import Model


class Controller:
    def __init__(self, view: View, model: Model):
        # the view, with the graphical elements of the UI
        self._view: View = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self.lat=None
        self.long=None
        self.forma=None

    def metti_opzioni_shape(self):
        lista = []
        for i in self._model.listaForme():
            lista.append(ft.dropdown.Option(key=str(i), data=i, on_click=self.read_store))
        return lista

    def read_store(self, e):
        self.forma = e.control.data
        self._model.forma = self.forma


    def handle_graph(self, e):

        self.lat = self._view.txt_latitude.value
        self._model.lat=self.lat
        self.long = self._view.txt_longitude.value
        self._model.long=self.long
        self._model.crea_Nodi()
        grafo = self._model.grafo
        nodi = grafo.nodes
        self._view.txt_result1.controls.append(ft.Text(f"numero nodi:{len(nodi)}"))
        self._view.update_page()
        self._model.creaArchi()
        archi=grafo.edges
        self._view.txt_result1.controls.append(ft.Text(f" numero archi:{len(archi)}"))
        self._view.btn_path.disabled = False
        self._view.update_page()


    def handle_path(self, e):
        lista=self._model.gradoNodo()
        for l in lista:
            self._view.txt_result2.controls.append(ft.Text(f"{l["nodo"]} :--------> {l['vicini']}"))
            self._view.update_page()
        pass

    def fill_ddshape(self):
        pass
