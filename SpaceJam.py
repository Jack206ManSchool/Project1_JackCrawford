from direct.showbase.ShowBase import ShowBase
from panda3d.core import SamplerState

class SpJm(ShowBase):

    def __init__(self):

        ShowBase.__init__(self)

        self.Universe = self.loader.loadModel("./Assets/Universe/Universe.x")
        self.Universe.reparentTo(self.render)
        uniTex = self.loader.loadTexture("./Assets/Universe/Universe.png")
        uniTex.setMagfilter(SamplerState.FT_nearest)
        self.Universe.setTexture(uniTex, 1)
        self.Universe.setScale(15000)

        self.objects = {"planets": [], "other": []}

        self.createPlanet([5000, 0, 0], 350, "Planet1.png")
        self.createPlanet([0, 5000, 0], 450, "Planet2.png")
        self.createPlanet([0, 0, 5000], 250, "Planet3.png")
        self.createPlanet([-5000, 0, 0], 550, "Planet4.png")
        self.createPlanet([0, -5000, 0], 150, "Planet5.png")
        self.createPlanet([0, 0, -5000], 150, "Planet6.png")

        self.SpaceStation = self.loader.loadModel("./Assets/Space Station/spaceStation.x")
        self.SpaceStation.reparentTo(self.render)
        spaceSatTex = self.loader.loadTexture("./Assets/Space Station/SpaceStation1_Dif2.png")
        spaceSatTex.setMagfilter(SamplerState.FT_nearest)
        self.SpaceStation.setTexture(spaceSatTex, 1)
        self.SpaceStation.setScale(75)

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



