from direct.showbase.ShowBase import ShowBase
from panda3d.core import SamplerState

class SpJm(ShowBase):

    def __init__(self):

        ShowBase.__init__(self)

        self.Universe = self.loader.loadModel("./Assets/Universe/Universe.x")
        self.Universe.reparentTo(self.render)
        uniTex = self.loader.loadTexture("./Assets/Universe/starfield-in-blue.jpg")
        self.Universe.setTexture(uniTex, 1)
        self.Universe.setScale(15000)

        self.planets = []

        self.createPlanet([5000, 0, 0], 350, "Planet1.png")
        self.createPlanet([0, 5000, 0], 450, "Planet2.png")
        self.createPlanet([0, 0, 5000], 250, "Planet3.png")
        self.createPlanet([-5000, 0, 0], 550, "Planet4.png")
        self.createPlanet([0, -5000, 0], 150, "Planet5.png")
        self.createPlanet([0, 0, -5000], 150, "Planet6.png")

    def createPlanet(self, pos: list, scale: int, texture: str):

        self.planets.append(self.loader.loadModel("./Assets/Planets/protoPlanet.x"))

        self.planets[-1].reparentTo(self.render)
        plnTex = self.loader.loadTexture(f"./Assets/Planets/{texture}")
        plnTex.setMagfilter(SamplerState.FT_nearest)
        self.planets[-1].setTexture(plnTex, 1)

        self.planets[-1].setPos(pos[0], pos[1], pos[2])
        self.planets[-1].setScale(scale)

app = SpJm()
app.run()



