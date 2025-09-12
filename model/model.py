import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self.grafo = nx.DiGraph()

    def getSelectY(self):
        y = DAO.getAnno()
        return y

    def aggiungiNodi(self, anno):
        raceIdAnno = DAO.getGareAnno(anno)
        result= DAO.getResult()
        piloti = DAO.getPiloti()

        for r in raceIdAnno:
            for res in result:
                if r == res.raceId:
                    if res.position is None:
                        pass
                    else:
                        for p in piloti:
                            if p.driverId == res.driverId:
                                self.grafo.add_node(p)
        print(f"il numero di nodi è {self.grafo.number_of_nodes()}")

    def aggiungiArchi(self, anno):
        listaNodi = list(self.grafo.nodes)  #lista dei nodi (oggetti di tipo driver)
        risAnno = DAO.getRisAnno(anno)

        for p1 in listaNodi: #per ogni pilota 1 nella lista nodi
            for p2 in listaNodi: #per ogni pilota 2 nella lista nodi
                if p1.driverId == p2.driverId: #se sono lo stesso pilota pass
                    pass
                else: #altrimenti se sono piloti diversi (nodi diversi)
                    peso = 0  # impongo una variabile per il peso che si aggiorna ad ogni ciclo
                    for ris1 in risAnno: #scorro i risultati e controllo che siano i risutati associati al pilota giusto
                        for ris2 in risAnno:
                            if ris1.raceId == ris2.raceId:
                                if p1.driverId == ris1.driverId and p2.driverId==ris2.driverId:
                                    if ris1.position<ris2.position:   #se p1 è arrivato prima di p2 aggiorno il peso e creo l'arco
                                        peso+=1
                    if peso ==0:
                        pass
                    else:
                        print(f"creato arco tra {p1.driverId} e {p2.driverId} con peso {peso}")
                        self.grafo.add_edge(p1, p2, weight=peso)

        print(f"il numero di archi è {self.grafo.number_of_edges()}")



    def creaGrafo(self, anno):
        self.aggiungiNodi(anno)
        self.aggiungiArchi(anno)
