from model.modello import Model
from UI.controller import Controller
from UI.view import View
from database.DAO import DAO
modello=Model()
modello.lat=41
modello.long=-100
modello.forma='sphere'
modello.crea_Nodi()
print(len(modello.grafo.nodes))
modello.creaArchi()
print(modello.gradoNodo())