class CEdge():
    def __init__(self):
        self.NextNode = ""
        self.bobot = 0


class CNode():
    def __init__(self):
        self.NamaNode = ""
        self.edge = []
        self.jarakKeTujuan = float('inf')


class CGraph():
    def __init__(self):
        self.Lnode = []

    def TambahNode(self, NamaNode):
        N = CNode()
        N.NamaNode = NamaNode
        self.Lnode.append(N)

    def CariNode(self, NamaCari):
        for n in self.Lnode:
            if n.NamaNode == NamaCari:
                return n
        return None

    def Hubung(self, NamaNodedari, NamaNodeke, jarak):
        N = self.CariNode(NamaNodedari)
        if N is None:
            print("Node", NamaNodedari, "Not Found")
            return
        edge = CEdge()
        edge.NextNode = NamaNodeke
        edge.bobot = jarak
        N.edge.append(edge)

    def initdijkstra(self):
        for n in self.Lnode:
            n.jarakKeTujuan = float('inf')

    def dijkstra(self, NamaNode, Jarak):
        n = self.CariNode(NamaNode)
        if n is None:
            return
        if n.jarakKeTujuan <= Jarak:
            return
        n.jarakKeTujuan = Jarak
        for e in n.edge:
            self.dijkstra(e.NextNode, Jarak + e.bobot)


# ===== BAGIAN INI YANG DIGANTI SESUAI SOAL =====
Gr = CGraph()
Gr.TambahNode("A")
Gr.TambahNode("B")
Gr.TambahNode("C")
Gr.TambahNode("D")
Gr.TambahNode("E")

Gr.Hubung("A", "B", 3)
Gr.Hubung("A", "C", 2)
Gr.Hubung("A", "D", 7)

Gr.Hubung("B", "A", 3)
Gr.Hubung("B", "D", 5)
Gr.Hubung("B", "E", 8)

Gr.Hubung("C", "A", 2)
Gr.Hubung("C", "D", 4)

Gr.Hubung("D", "A", 7)
Gr.Hubung("D", "B", 5)
Gr.Hubung("D", "C", 9)
Gr.Hubung("D", "E", 12)

Gr.Hubung("E", "B", 8)
Gr.Hubung("E", "D", 12)

Gr.initdijkstra()
Gr.dijkstra("C", 0)        # ganti "C" sesuai node asal
for n in Gr.Lnode:
    print(n.NamaNode, n.jarakKeTujuan)