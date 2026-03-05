from PyQt5 import QtWidgets as qtw, QtCore as qtc, QtGui as qtg, Qt as qt
from PyQt5.uic import loadUiType
from main import Am,Fm


import sys

Ui_MainWindow = loadUiType("Cu.ui")


class AnotherWindow(qtw.QWidget):

    def __init__(self, TimePic: str, FreqPic: str):
        super().__init__()
        layout = qtw.QHBoxLayout()
        self.TimeDomain = qtw.QLabel("Another Window")
        self.FrequencyDomain = qtw.QLabel("ff Window")

        pix1 = qtg.QPixmap(TimePic)
        pix2 = qtg.QPixmap(FreqPic)
        self.TimeDomain.setPixmap(pix1)
        self.TimeDomain.setScaledContents(True)
        self.FrequencyDomain.setPixmap(pix2)
        self.FrequencyDomain.setScaledContents(True)
        layout.addWidget(self.TimeDomain)
        layout.addWidget(self.FrequencyDomain)

        self.setLayout(layout)
        # self.label.setPixmap(pix.scaled(self.label.width(),self.label.height()))
class AnotherWindow2(qtw.QWidget):

    def __init__(self, TimePic: str):
        super().__init__()
        layout = qtw.QHBoxLayout()
        self.TimeDomain = qtw.QLabel("Another Window")

        pix1 = qtg.QPixmap(TimePic)
        self.TimeDomain.setPixmap(pix1)
        self.TimeDomain.setScaledContents(True)
        layout.addWidget(self.TimeDomain)

        self.setLayout(layout)
        # self.label.setPixmap(pix.scaled(self.label.width(),self.label.height()))



class MainWindow(qtw.QMainWindow):
    CA: int
    CF: int
    MA: int
    MF: int
    MI: int
    S: int
    Pic: Am
    pop: qtw.QMessageBox

    def __init__(self, parent=False):
        qtw.QMainWindow.__init__(self)
        self.w: AnotherWindow = None

        self.ui = Ui_MainWindow[0]()
        self.ui.setupUi(self)
        self.pressing = False
        self.ui.Draw.clicked.connect(lambda: self.draw())
        self.ui.Draw.clicked.connect(lambda: self.openSecondDialog())
        self.ui.Draw_2.clicked.connect(lambda: self.draw2())
        self.ui.Draw_2.clicked.connect(lambda: self.openSecondDialog())


        # self.ui.Draw.clicked.connect(lambda: self.P())

    def openSecondDialog(self):
        self.w = AnotherWindow(self.name, self.name+"F")
        self.w.show()
    def openSecondDialog2(self):
        self.w = AnotherWindow2(self.name)
        self.w.show()
    def draw(self):

        self.MF = int(self.ui.MF.displayText())
        self.MA = int(self.ui.MA.displayText())
        self.CF = int(self.ui.CF.displayText())
        self.CA = int(self.ui.CA.displayText())
        self.S = int(self.ui.S.displayText())
        self.name = self.ui.name.displayText()
        self.Pic = Am([self.MA, self.MF], [self.CA, self.CF], self.S, self.name)
        self.Pic.polt_T()
        self.Pic.Freq()


        # except:
        #     print("Pass prameter")
    def draw2(self):
        self.MF = int(self.ui.MF_2.displayText())
        self.MA = int(self.ui.AM.displayText())
        self.CF = int(self.ui.CF_2.displayText())
        self.CA = int(self.ui.AC.displayText())
        self.S = int(self.ui.S_2.displayText())
        self.name = self.ui.name_2.displayText()
        self.Pic2 = Fm(self.MF,self.MA,self.CF,self.CA,self.S,self.name)
        self.Pic2.plot()

def Run():
    app = qtw.QApplication(sys.argv)
    gui = MainWindow()
    gui.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    Run()
