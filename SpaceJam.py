from direct.showbase.ShowBase import ShowBase
from panda3d.core import SamplerState

class SpJm(ShowBase):

    def __init__(self):

        ShowBase.__init__(self)

        self.objects = {"planets": [], "other": []}

        self.createObject("other", [0, 0, 0], 15000, "Universe/Universe.png", "Universe/Universe.x")

        self.createPlanet([5000, 0, 0], 350, "Planet1.png")
        self.createPlanet([0, 5000, 0], 450, "Planet2.png")
        self.createPlanet([0, 0, 5000], 250, "Planet3.png")
        self.createPlanet([-5000, 0, 0], 550, "Planet4.png")
        self.createPlanet([0, -5000, 0], 150, "Planet5.png")
        self.createPlanet([0, 0, -5000], 150, "Planet6.png")

        self.createObject("other", [0, 0, 0], 75, "Space Station/SpaceStation1_Dif2.png", "Space Station/spaceStation.x")

        self.createObject("other", [-1050, -212, -700], 75, "Spaceships/spacejet_c.png", "Spaceships/Dumbledore.x")


    def createPlanet(self, pos: list, scale: int, texture: str):
        self.createObject("planets", pos, scale, f"Planets/{texture}", "Planets/protoPlanet.x")


    def createObject(self, group: str, pos: list, scale: int, texture: str, model: str):

        self.objects[group].append(self.loader.loadModel(f"./Assets/{model}"))

        self.objects[group][-1].reparentTo(self.render)
        objTex = self.loader.loadTexture(f"./Assets/{texture}")
        objTex.setMagfilter(SamplerState.FT_nearest)
        self.objects[group][-1].setTexture(objTex, 1)

        self.objects[group][-1].setPos(pos[0], pos[1], pos[2])
        self.objects[group][-1].setScale(scale)

app = SpJm()
app.run()



