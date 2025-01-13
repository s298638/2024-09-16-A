
from database.DAO import DAO
import networkx as nx


class Model:
    def __init__(self):
        self.lat=None
        self.long=None
        self.forma=None
        self.grafo=nx.Graph()
        pass


    def listaForme(self):
        return DAO.getForme()

    def crea_Nodi(self):
        listaN=DAO.getNodi(self.lat, self.forma,self.long)
        for l in listaN:
            self.grafo.add_node(l)

    def creaArchi(self):
        self.crea_Nodi()
        for n1 in self.grafo.nodes:
            for n2 in self.grafo.nodes:
                if n1!=n2:
                    if DAO.getArchi(n1,n2)>0:
                        self.grafo.add_edge(n1,n2, weight=DAO.getPeso(n1,n2))

    def gradoNodo(self):
        lista5=[]
        for n in self.grafo.nodes:
            lista5.append({"nodo":n, "vicini":len(list(nx.neighbors(self.grafo,n)))})
        listNew=sorted(lista5, key=lambda x: x["vicini"], reverse=True)
        return listNew[:5]






