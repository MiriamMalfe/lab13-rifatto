import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDY(self, dd: ft.Dropdown()):
        listaAnni = self._model.getSelectY()
        for a in listaAnni:
            dd.options.append(ft.dropdown.Option(text=a,
                                                 data=a,
                                                 on_click=self.readDDA))


    def readDDA(self, e):
        if e.control.data is None:
            self.ddAnno = None
        else:
            self.ddAnno = e.control.data

    def handleCreaGrafo(self,e):
        self._model.aggiungiNodi(self.ddAnno)
        self._model.aggiungiArchi(self.ddAnno)

    def handleCerca(self, e):
        pass

