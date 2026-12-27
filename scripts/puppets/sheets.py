"""Every sheet of the site: how to draw it and at which scale.

Each function returns (parts, joints, options for export). Imports stay inside
the functions because importing the tree of life already draws it.
"""
from importlib import import_module

def module(name): return import_module(name)

def battle(name, scale):
    def make(font):
        m = module(f"battle.{name}")
        return m.parts(), m.J, {"scale": scale, "extra": {"hit": m.HIT}}
    return make

def product(name, scale):
    def make(font):
        g = getattr(module(f"product.{name}"), name)()
        return g["parts"], g["joints"], {"scale": scale}
    return make

def crew(name, scale):
    def make(font):
        g = getattr(module(f"crew.{name}"), name)()
        return g["parts"], g["joints"], {"scale": scale}
    return make

def cast(name):
    def make(font):
        heal = module("cast.heal")
        P = heal.Puppet(heal.build(name)); b = P.bounds(0)
        return {"body": P.regions}, {}, {"scale": min(1.0, 636/max(b[2]-b[0]+8, b[3]-b[1]+8))}
    return make

def kayon(font):
    return {"body": module("scene.kayon").regs}, {}, {"scale": .9}

def satria(font):
    g = module("scene.satria").satria()
    return g["parts"], g["joints"], {"scale": 1.0}

def debog(font):
    return {"body": module("scene.trunk").trunk()}, {}, {"scale": 1.0, "maxw": 2100}

def nama(font):
    parts, joints, extra = module("scene.nama").nama(font)
    return parts, joints, {"scale": 1.0, "extra": extra}

def pasukan(font):
    return module("crew.pasukan").crew(), {}, {"scale": .92, "quality": 70}

def suara(font):
    wave = module("product.suara").leaf_wave
    return {f"w{i+1}": wave(i) for i in range(5)}, {}, {"scale": 1.4}

def uang(font):
    items = module("product.uang").ITEMS
    return {k: f() for k, f in items.items()}, {}, {"scale": 2.4}

SHEETS = {
    "kayon": kayon, "satria": satria, "debog": debog, "nama": nama, "pasukan": pasukan,
    "dalang": crew("dalang", 1.0), "blencong": crew("blencong", 1.2), "gamelan": crew("gamelan", 1.1),
    "ksatria": battle("ksatria", .8), "cakil": battle("cakil", 1.0), "gembrot": battle("gembrot", 1.1),
    "kembar": battle("kembar", .85), "kutu": battle("kutu", 1.75),
    "guru": product("guru", .95), "siswa": product("siswa", 1.3), "celeng": product("celeng", 1.2),
    "keluarga": product("keluarga", 1.2), "suara": suara, "uang": uang,
    **{i: cast(i) for i in ("beo", "kuli", "kepala", "busana", "pinguin", "siger",
                            "cendekia", "kembang", "pengantin", "kuda", "menara", "burungbesi")},
}
