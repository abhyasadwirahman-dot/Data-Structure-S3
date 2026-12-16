class CEdge():
    def __init__(self):
        self.NextNode =""
        self.Bobot =0
class CNode():
    def __init__(self):
        self.NamaNode =""
        self.edge =[]
        self.JarakKeTujuan =10000000000000000

class CGraph():
    def __init__(self):
        self.LNode=[]

    def TambahNode(self,NamaNode):
        N = CNode()

        N.NamaNode =NamaNode
        self.LNode.append(N)
    def CariNode(self,NamaCari):
        for n in self.LNode:
            if n.NamaNode == NamaCari:
                return n
        return None 
    def Hubung(self ,NamaNodeDari, NamaNodeKe,Jarak):
        N = self.CariNode(NamaNodeDari)
        edge =CEdge()
        edge.NextNode = NamaNodeKe
        edge.Bobot = Jarak
        N.edge.append(edge)
    def InitDjikstra(self):
        for n in self.LNode:
            self.JarakKeTujuan =10000000000000000


    def DJikstra(self, NamaNodeTujuan,Jarak):

        n = self.CariNode(NamaNodeTujuan)



        if n.JarakKeTujuan<Jarak :
            return
      
        n.JarakKeTujuan=Jarak
        print(len(n.edge))
        for e in  n.edge:
        
            NamaNext =e.NextNode
            PanjangEdge = e.Bobot
            self.DJikstra(NamaNext, PanjangEdge+Jarak)






Gr= CGraph()
Gr.TambahNode("A")
Gr.TambahNode("B")
Gr.TambahNode("C")
Gr.TambahNode("D")
Gr.TambahNode("E")

Gr.Hubung("A", "B", 6)
Gr.Hubung("A", "D", 3)
Gr.Hubung("A", "E", 2)


Gr.Hubung("B", "A", 6)
Gr.Hubung("B", "D", 1)
Gr.Hubung("B", "C", 2)

Gr.Hubung("C", "B", 2)
Gr.Hubung("C", "D", 4)

Gr.Hubung("D", "C", 4)
Gr.Hubung("D", "B", 1)
Gr.Hubung("D", "A", 3)
Gr.Hubung("D", "E", 4)

Gr.Hubung("E", "D", 4)
Gr.Hubung("E", "A", 2)




Gr.InitDjikstra()
Gr.DJikstra("C", 0)
for N in Gr.LNode:
    print(N.NamaNode, N.JarakKeTujuan)