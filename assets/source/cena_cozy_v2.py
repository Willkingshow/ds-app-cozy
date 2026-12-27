# Prova Blender headless: diorama cozy pet (casinha, lago, jardim, cachorro)
# Gera cena animada 5s (120 frames @24fps), render still + frames, exporta glTF.
import bpy, math, os, random
from mathutils import Vector

random.seed(7)
OUT = os.path.expanduser("~/workspace/planner-cozy-blender")
FRAMES = 120

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, FRAMES
scene.render.fps = 24

# ---------- materiais (textura pintada procedural -> imagem, exporta no GLB) ----------
def painted_texture():
    # manchas suaves tipo pincelada, multiplicadas sobre a cor base
    size = 256
    img = bpy.data.images.new("pintura", size, size)
    px = []
    blobs = [(random.uniform(0, size), random.uniform(0, size), random.uniform(18, 60),
              random.uniform(-0.05, 0.05)) for _ in range(90)]
    for y in range(size):
        for x in range(size):
            v = 0.97 + 0.02 * math.sin(x * 0.11 + y * 0.07)
            for bx, by, br, bv in blobs:
                d = math.hypot(x - bx, y - by)
                if d < br:
                    v += bv * (1 - d / br)
            v = max(0.78, min(1.08, v))
            px += [v, v, v, 1.0]
    img.pixels = px
    img.pack()
    return img

PAINT = painted_texture()

def mat(name, rgb, rough=0.9, emit=None, emit_strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = rough
    nodes, links = m.node_tree.nodes, m.node_tree.links
    tex = nodes.new("ShaderNodeTexImage"); tex.image = PAINT
    mix = nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
    mix.inputs[6].default_value = (*rgb, 1)   # A = cor base
    links.new(tex.outputs["Color"], mix.inputs[7])  # B = pincelada
    mix.inputs[0].default_value = 1.0
    links.new(mix.outputs[2], bsdf.inputs["Base Color"])
    if emit:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1)
        bsdf.inputs["Emission Strength"].default_value = emit_strength
    return m

M = {
    "grass":  mat("grass",  (0.20, 0.50, 0.23)),
    "grass2": mat("grass2", (0.30, 0.60, 0.28)),
    "dirt":   mat("dirt",   (0.55, 0.38, 0.25)),
    "water":  mat("water",  (0.12, 0.42, 0.68), rough=0.15),
    "wall":   mat("wall",   (0.98, 0.90, 0.78)),
    "roof":   mat("roof",   (0.85, 0.35, 0.28)),
    "wood":   mat("wood",   (0.50, 0.33, 0.20)),
    "door":   mat("door",   (0.30, 0.55, 0.50)),
    "window": mat("window", (1.0, 0.85, 0.45), emit=(1.0, 0.75, 0.35), emit_strength=1.2),
    "trunk":  mat("trunk",  (0.42, 0.28, 0.18)),
    "leaf":   mat("leaf",   (0.16, 0.44, 0.22)),
    "leaf2":  mat("leaf2",  (0.95, 0.62, 0.70)),  # cerejeira
    "stone":  mat("stone",  (0.75, 0.73, 0.70)),
    "dog":    mat("dog",    (0.88, 0.64, 0.40)),
    "dog2":   mat("dog2",   (0.70, 0.50, 0.32)),
    "cream":  mat("cream",  (0.99, 0.96, 0.90)),
    "black":  mat("black",  (0.08, 0.08, 0.10)),
    "koi":    mat("koi",    (0.95, 0.45, 0.15)),
    "pink":   mat("pink",   (0.96, 0.55, 0.65)),
    "yellow": mat("yellow", (0.98, 0.80, 0.30)),
    "purple": mat("purple", (0.62, 0.50, 0.85)),
    "white":  mat("white",  (0.98, 0.98, 0.96)),
    "bfly":   mat("bfly",   (0.55, 0.65, 0.95)),
    "bfly2":  mat("bfly2",  (0.96, 0.60, 0.35)),
    "cat":    mat("cat",    (0.62, 0.55, 0.66)),
    "cat2":   mat("cat2",   (0.38, 0.36, 0.42)),
    "roof2":  mat("roof2",  (0.72, 0.28, 0.22)),
    "lantern":mat("lantern",(1.0, 0.80, 0.40), emit=(1.0, 0.72, 0.30), emit_strength=2.2),
    "moon":   mat("moon",   (0.98, 0.95, 0.82), emit=(0.95, 0.92, 0.78), emit_strength=1.6),
    "star":   mat("star",   (1.0, 0.98, 0.88), emit=(1.0, 0.97, 0.85), emit_strength=2.5),
    "firefly":mat("firefly",(0.85, 1.0, 0.45), emit=(0.75, 1.0, 0.35), emit_strength=3.0),
    "bush":   mat("bush",   (0.24, 0.48, 0.27)),
    "mush":   mat("mush",   (0.88, 0.32, 0.30)),
}

def link(obj, material=None, parent=None):
    if material:
        obj.data.materials.append(material)
    if parent:
        obj.parent = parent
    return obj

def cube(name, loc, scale, material, parent=None, rot=(0,0,0), bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new("bev", "BEVEL"); mod.width = bevel; mod.segments = 2
        bpy.ops.object.shade_smooth()
    return link(o, material, parent)

def sphere(name, loc, scale, material, parent=None, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, segments=seg, ring_count=max(8, seg//2))
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.shade_smooth()
    return link(o, material, parent)

def cyl(name, loc, radius, depth, material, parent=None, rot=(0,0,0), verts=24):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=radius, depth=depth, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name
    bpy.ops.object.shade_smooth()
    return link(o, material, parent)

def cone(name, loc, r1, depth, material, parent=None, rot=(0,0,0), verts=24):
    bpy.ops.mesh.primitive_cone_add(location=loc, radius1=r1, radius2=0, depth=depth, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name
    bpy.ops.object.shade_smooth()
    return link(o, material, parent)

def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); o.location = loc
    scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o

def key(obj, frame, loc=None, rot=None, scale=None):
    if loc is not None:
        obj.location = loc; obj.keyframe_insert("location", frame=frame)
    if rot is not None:
        obj.rotation_euler = rot; obj.keyframe_insert("rotation_euler", frame=frame)
    if scale is not None:
        obj.scale = scale; obj.keyframe_insert("scale", frame=frame)

# ---------- mundo / luz / câmera ----------
world = bpy.data.worlds.new("World"); scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.62, 0.80, 0.92, 1)  # céu azul suave
bg.inputs[1].default_value = 0.55

bpy.ops.object.light_add(type="SUN", location=(6, -4, 10))
sun = bpy.context.object; sun.name = "Sol"
sun.data.energy = 3.2; sun.data.color = (1.0, 0.88, 0.72)
sun.rotation_euler = (math.radians(48), math.radians(12), math.radians(35))

bpy.ops.object.camera_add(location=(0, -13.8, 7.4))
cam = bpy.context.object; scene.camera = cam
cam.data.lens = 40
# mira no centro da cena
direction = Vector((0, 0.2, 0.7)) - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
# câmera respira (dolly leve em loop)
key(cam, 1, loc=(0, -13.8, 7.4)); key(cam, 60, loc=(0, -13.1, 7.1)); key(cam, FRAMES, loc=(0, -13.8, 7.4))

# ---------- ilha / chão ----------
cyl("IlhaTopo", (0, 0, -0.25), 4.6, 0.5, M["grass"], verts=48)
cone("IlhaBase", (0, 0, -1.7), 4.6, 2.4, M["dirt"], rot=(math.pi, 0, 0), verts=48)
sphere("Colina", (-2.6, 2.2, -0.15), (2.2, 1.8, 0.55), M["grass2"])
sphere("Colina2", (3.0, 2.4, -0.2), (1.9, 1.6, 0.5), M["grass2"])

# caminho de pedras até a casinha
for i in range(5):
    t = i / 4
    sphere(f"Pedra{i}", (0.9 - 1.5*t + 0.25*math.sin(t*5), -3.4 + 2.6*t, 0.03),
           (0.34, 0.26, 0.07), M["stone"], seg=16)

# ---------- lago + carpa ----------
pond = cyl("Lago", (2.35, -1.55, 0.02), 1.45, 0.08, M["water"], verts=40)
pond.scale = (1.15, 0.85, 1)
for i in range(4):  # vitórias-régias
    a = i * 1.7
    cyl(f"Lily{i}", (2.35 + 0.95*math.cos(a), -1.55 + 0.65*math.sin(a), 0.08),
        0.22, 0.03, M["leaf"], verts=16)
sphere("FlorLago", (3.1, -1.1, 0.16), (0.13, 0.13, 0.10), M["pink"], seg=16)

koi_pivot = empty("CarpaPivot", (2.35, -1.55, 0.10))
koi = sphere("Carpa", (0.85, 0, 0), (0.34, 0.13, 0.07), M["koi"], parent=koi_pivot, seg=16)
cone("CarpaCauda", (0.48, 0, 0), 0.13, 0.28, M["koi"], parent=koi_pivot,
     rot=(0, math.radians(90), 0), verts=12)
key(koi_pivot, 1, rot=(0, 0, 0)); key(koi_pivot, FRAMES, rot=(0, 0, math.radians(360)))

# ---------- casinha ----------
house = empty("Casinha", (-1.55, 1.35, 0))
cube("Parede", (0, 0, 0.85), (1.25, 1.0, 0.85), M["wall"], parent=house, bevel=0.06)
# telhado prisma: cubo girado 45° no eixo X (cumeeira ao longo de X), base escondida na parede
cube("Telhado", (0, 0, 1.72), (1.5, 0.92, 0.92), M["roof"], parent=house,
     rot=(math.radians(45), 0, 0), bevel=0.03)
cube("Chamine", (0.75, 0.3, 2.45), (0.20, 0.20, 0.45), M["stone"], parent=house, bevel=0.03)
cube("Porta", (0.35, -1.02, 0.62), (0.34, 0.06, 0.62), M["door"], parent=house, bevel=0.05)
sphere("Macaneta", (0.58, -1.10, 0.62), (0.05, 0.05, 0.05), M["yellow"], parent=house, seg=12)
cube("JanelaE", (-0.62, -1.02, 1.05), (0.30, 0.06, 0.30), M["window"], parent=house, bevel=0.03)
cube("JanelaD", (0.95, -0.55, 1.05), (0.06, 0.30, 0.30), M["window"], parent=house, bevel=0.03)
# fumacinha da chaminé (esferas subindo em loop)
for i in range(3):
    puff = sphere(f"Fumaca{i}", (-0.8, 1.65, 2.9), (0.16, 0.16, 0.16), M["white"], seg=12)
    f0 = 1 + i * 40
    for f, dz, s in [(f0, 0, 0.6), (f0 + 39, 0.9, 1.5)]:
        ff = ((f - 1) % FRAMES) + 1
        key(puff, ff, loc=(-0.8 + 0.25*dz, 1.65, 2.9 + dz), scale=(s, s, s))

# ---------- árvores ----------
def tree(name, loc, s, leaf_mat):
    g = empty(name, loc)
    cyl(name+"Tronco", (0, 0, 0.55*s), 0.14*s, 1.1*s, M["trunk"], parent=g)
    sphere(name+"Copa1", (0, 0, 1.55*s), (0.85*s, 0.85*s, 0.80*s), leaf_mat, parent=g)
    sphere(name+"Copa2", (0.55*s, 0.15*s, 1.15*s), (0.55*s, 0.55*s, 0.52*s), leaf_mat, parent=g)
    sphere(name+"Copa3", (-0.55*s, -0.1*s, 1.2*s), (0.58*s, 0.58*s, 0.55*s), leaf_mat, parent=g)
    # balanço suave
    key(g, 1, rot=(0, 0, math.radians(-1.2)))
    key(g, 60, rot=(0, 0, math.radians(1.2)))
    key(g, FRAMES, rot=(0, 0, math.radians(-1.2)))
    return g

tree("ArvoreCerejeira", (-3.3, 0.6, 0), 1.15, M["leaf2"])
tree("ArvoreVerde", (3.5, 1.2, 0), 0.95, M["leaf"])
tree("ArvorePequena", (-3.6, -1.9, 0), 0.62, M["leaf"])

# cerca baixinha
for i in range(6):
    x = -3.9 + i * 0.62
    cube(f"Cerca{i}", (x, -3.15, 0.28), (0.07, 0.05, 0.30), M["wood"], bevel=0.02)
cube("CercaBarra", (-2.35, -3.15, 0.36), (1.62, 0.04, 0.06), M["wood"])

# ---------- jardim que floresce ----------
flower_mats = [M["pink"], M["yellow"], M["purple"], M["white"], M["pink"]]
spots = [(-0.2,-2.9),(0.7,-3.3),(1.5,-3.0),(-1.2,-3.4),(0.2,-2.2),
         (-3.1,-0.9),(3.9,-0.4),(1.1,2.9),(-0.4,3.2),(2.2,3.1),
         (-2.9,-2.8),(4.0,0.6),(-1.8,-1.6),(0.9,-1.9),(-3.8,1.9)]
for i, (x, y) in enumerate(spots):
    g = empty(f"Flor{i}", (x, y, 0))
    cyl(f"Flor{i}Caule", (0, 0, 0.16), 0.025, 0.32, M["leaf"], parent=g, verts=8)
    sphere(f"Flor{i}Centro", (0, 0, 0.36), (0.09, 0.09, 0.08), M["yellow"], parent=g, seg=12)
    for p in range(5):
        a = p * math.tau / 5
        sphere(f"Flor{i}Petala{p}", (0.15*math.cos(a), 0.15*math.sin(a), 0.34),
               (0.11, 0.11, 0.06), flower_mats[i % len(flower_mats)], parent=g, seg=12)
    # nasce fechada e abre em cascata (recompensa do hábito)
    start = 8 + (i % 5) * 14
    key(g, 1, scale=(0.25, 0.25, 0.25))
    key(g, start, scale=(0.25, 0.25, 0.25))
    key(g, start + 22, scale=(1.15, 1.15, 1.15))
    key(g, start + 30, scale=(1.0, 1.0, 1.0))
    key(g, FRAMES, scale=(1.0, 1.0, 1.0))

# grama tufos
for i in range(26):
    a, r = random.uniform(0, math.tau), random.uniform(1.2, 4.2)
    x, y = r*math.cos(a), r*math.sin(a)
    if math.hypot(x-2.35, y+1.55) < 1.7: continue
    cone(f"Grama{i}", (x, y, 0.14), 0.09, 0.30, M["grass2"], verts=8)

# ---------- cachorro ----------
dog = empty("Cachorro", (0.55, -0.55, 0))
dog.rotation_euler = (0, 0, math.radians(-18))
body = sphere("Corpo", (0, 0, 0.52), (0.62, 0.42, 0.40), M["dog"], parent=dog)
sphere("Barriga", (0.05, 0, 0.42), (0.52, 0.36, 0.32), M["cream"], parent=dog)
head_g = empty("Cabeca", (0.62, 0, 0.78), parent=dog)
sphere("CabecaBola", (0, 0, 0), (0.36, 0.34, 0.33), M["dog"], parent=head_g)
sphere("Focinho", (0.30, 0, -0.08), (0.20, 0.17, 0.15), M["cream"], parent=head_g)
sphere("Nariz", (0.47, 0, -0.03), (0.07, 0.08, 0.06), M["black"], parent=head_g, seg=12)
for sgn, nm in [(1, "E"), (-1, "D")]:
    sphere(f"Olho{nm}", (0.27, 0.17*sgn, 0.10), (0.055, 0.055, 0.07), M["black"], parent=head_g, seg=12)
    ear = sphere(f"Orelha{nm}", (-0.08, 0.30*sgn, 0.10), (0.16, 0.09, 0.30), M["dog2"], parent=head_g)
    key(ear, 1, rot=(math.radians(8*sgn), 0, 0))
    key(ear, 30, rot=(math.radians(-6*sgn), 0, 0))
    key(ear, 60, rot=(math.radians(8*sgn), 0, 0))
    key(ear, 90, rot=(math.radians(-6*sgn), 0, 0))
    key(ear, FRAMES, rot=(math.radians(8*sgn), 0, 0))
for lx, ly in [(0.38, 0.24), (0.38, -0.24), (-0.38, 0.24), (-0.38, -0.24)]:
    cyl("Perna", (lx, ly, 0.20), 0.11, 0.40, M["dog"], parent=dog, verts=12)
    sphere("Pata", (lx+0.05, ly, 0.06), (0.14, 0.11, 0.07), M["cream"], parent=dog, seg=12)
tail_g = empty("RaboPivot", (-0.58, 0, 0.68), parent=dog)
cone("Rabo", (-0.26, 0, 0.14), 0.10, 0.55, M["dog2"], parent=tail_g,
     rot=(0, math.radians(115), 0), verts=12)
# rabo abanando (loop)
for f in range(1, FRAMES + 1, 10):
    ang = 28 if (f // 10) % 2 == 0 else -28
    key(tail_g, f, rot=(0, 0, math.radians(ang)))
# respiração + pulinho de alegria no meio
key(dog, 1, loc=(0.55, -0.55, 0)); key(dog, 30, loc=(0.55, -0.55, 0.03))
key(dog, 55, loc=(0.55, -0.55, 0)); key(dog, 63, loc=(0.55, -0.55, 0.34))
key(dog, 71, loc=(0.55, -0.55, 0)); key(dog, 95, loc=(0.55, -0.55, 0.03))
key(dog, FRAMES, loc=(0.55, -0.55, 0))
key(head_g, 1, rot=(0, 0, 0)); key(head_g, 40, rot=(0, math.radians(-7), math.radians(6)))
key(head_g, 80, rot=(0, math.radians(5), math.radians(-6))); key(head_g, FRAMES, rot=(0, 0, 0))

# corações subindo no pulinho
for i in range(3):
    h = sphere(f"Coracao{i}", (1.25 + 0.25*i, -0.75 + 0.2*i, 1.1), (0.10, 0.06, 0.11), M["pink"], seg=12)
    key(h, 1, scale=(0.001, 0.001, 0.001)); key(h, 58 + i*4, scale=(0.001, 0.001, 0.001))
    key(h, 66 + i*4, scale=(1, 1, 1), loc=(1.25 + 0.25*i, -0.75 + 0.2*i, 1.45))
    key(h, 88 + i*4, scale=(0.001, 0.001, 0.001), loc=(1.35 + 0.25*i, -0.75 + 0.2*i, 1.95))
    key(h, FRAMES, scale=(0.001, 0.001, 0.001))

# ---------- borboletas ----------
def butterfly(name, center, radius, material, phase):
    pivot = empty(name+"Pivot", center)
    b = empty(name, (radius, 0, 0), parent=pivot)
    sphere(name+"Corpo", (0, 0, 0), (0.16, 0.045, 0.045), M["black"], parent=b, seg=10)
    wings = []
    for sgn in (1, -1):
        w = sphere(name+f"Asa{sgn}", (0, 0.17*sgn, 0.02), (0.15, 0.17, 0.02), material, parent=b, seg=12)
        wings.append((w, sgn))
    key(pivot, 1, rot=(0, 0, phase)); key(pivot, FRAMES, rot=(0, 0, phase + math.tau))
    for f in range(1, FRAMES + 1, 6):
        flap = 55 if (f // 6) % 2 == 0 else -15
        for w, sgn in wings:
            key(w, f, rot=(math.radians(flap*sgn), 0, 0))
    key(b, 1, loc=(radius, 0, 0)); key(b, 30, loc=(radius, 0, 0.28))
    key(b, 60, loc=(radius, 0, 0)); key(b, 90, loc=(radius, 0, 0.28))
    key(b, FRAMES, loc=(radius, 0, 0))

butterfly("Borboleta1", (-1.2, -1.6, 1.5), 1.5, M["bfly"], 0.5)
butterfly("Borboleta2", (2.4, 0.6, 1.8), 1.2, M["bfly2"], 2.8)

# nuvens fofas
for i, (x, y, z, s) in enumerate([(-3.4, 3.6, 3.6, 0.8), (3.2, 4.0, 4.1, 1.0), (0.4, 4.6, 4.6, 0.7)]):
    g = empty(f"Nuvem{i}", (x, y, z))
    sphere(f"Nuvem{i}a", (0, 0, 0), (0.85*s, 0.45*s, 0.38*s), M["white"], parent=g)
    sphere(f"Nuvem{i}b", (0.6*s, 0, 0.12*s), (0.6*s, 0.4*s, 0.34*s), M["white"], parent=g)
    sphere(f"Nuvem{i}c", (-0.6*s, 0, 0.08*s), (0.55*s, 0.38*s, 0.30*s), M["white"], parent=g)
    key(g, 1, loc=(x, y, z)); key(g, 60, loc=(x + 0.5, y, z)); key(g, FRAMES, loc=(x, y, z))

# ---------- detalhe casinha/jardim (v2) ----------
# telhas: fileiras no telhado frontal
for r in range(3):
    cube(f"Telha{r}", (-1.55, 0.98 - r*0.34, 2.48 - r*0.34), (1.52, 0.17, 0.035),
         M["roof2"] if r % 2 else M["roof"], rot=(math.radians(45), 0, 0), bevel=0.02)
# varandinha + degrau + floreiras nas janelas
cube("Varanda", (-1.2, 0.05, 0.10), (0.85, 0.42, 0.10), M["wood"], bevel=0.03)
cube("Degrau", (-1.2, -0.42, 0.05), (0.55, 0.20, 0.05), M["stone"], bevel=0.02)
for i, wx in enumerate([-2.17, -0.55]):
    cube(f"Floreira{i}", (wx, 0.28, 0.68), (0.34, 0.12, 0.12), M["wood"], bevel=0.02)
    for j in range(3):
        sphere(f"Floreira{i}Flor{j}", (wx - 0.2 + j*0.2, 0.28, 0.82),
               (0.09, 0.09, 0.08), [M["pink"], M["yellow"], M["purple"]][j], seg=10)
# janela redonda no sótão
cyl("JanelaRedonda", (-1.55, 0.30, 1.95), 0.24, 0.08, M["window"], rot=(math.radians(90), 0, 0), verts=24)
# caixa de correio + banquinho + cogumelos + arbustos
cube("CorreioPoste", (0.15, -2.6, 0.35), (0.05, 0.05, 0.35), M["wood"])
cube("Correio", (0.15, -2.6, 0.78), (0.24, 0.16, 0.16), M["door"], bevel=0.04)
cube("BancoAssento", (-3.2, -1.1, 0.42), (0.62, 0.22, 0.06), M["wood"], bevel=0.02)
cube("BancoEncosto", (-3.2, -0.86, 0.72), (0.62, 0.05, 0.30), M["wood"], bevel=0.02)
for bx in (-3.65, -2.75):
    cube("BancoPe", (bx, -1.1, 0.20), (0.06, 0.18, 0.20), M["wood"])
for i, (x, y, s) in enumerate([(-3.9, 1.6, 1.0), (3.9, 2.2, 0.8), (-0.6, 3.6, 0.7), (1.8, -3.6, 0.9)]):
    sphere(f"Arbusto{i}", (x, y, 0.34*s), (0.55*s, 0.5*s, 0.42*s), M["bush"])
    sphere(f"Arbusto{i}b", (x+0.4*s, y+0.1, 0.26*s), (0.38*s, 0.35*s, 0.30*s), M["leaf"])
for i, (x, y) in enumerate([(-3.5, -2.5), (3.6, -2.9), (-2.2, 3.3)]):
    cyl(f"Cogumelo{i}Pe", (x, y, 0.12), 0.09, 0.24, M["cream"], verts=12)
    sphere(f"Cogumelo{i}Chapeu", (x, y, 0.28), (0.24, 0.24, 0.15), M["mush"], seg=16)
    sphere(f"Cogumelo{i}Pinta", (x+0.08, y-0.12, 0.38), (0.05, 0.05, 0.03), M["white"], seg=8)
# lanternas do caminho (acesas à noite no app)
for i, (x, y) in enumerate([(0.35, -2.9), (-0.55, -1.9), (-1.15, -0.85)]):
    cyl(f"Lanterna{i}Poste", (x, y, 0.30), 0.035, 0.60, M["wood"], verts=10)
    sphere(f"Lanterna{i}", (x, y, 0.68), (0.13, 0.13, 0.16), M["lantern"], seg=14)
    cone(f"Lanterna{i}Chapeu", (x, y, 0.88), 0.20, 0.16, M["roof"], verts=14)

# ---------- gato (opção no app: grupo "Gato", app alterna com "Cachorro") ----------
cat = empty("Gato", (1.15, -2.55, 0))
cat.rotation_euler = (0, 0, math.radians(-62))
sphere("GatoCorpo", (0, 0, 0.34), (0.42, 0.34, 0.34), M["cat"], parent=cat)   # sentado
sphere("GatoPeito", (0.22, 0, 0.30), (0.26, 0.24, 0.28), M["cream"], parent=cat)
cat_head = empty("GatoCabeca", (0.18, 0, 0.78), parent=cat)
sphere("GatoCabecaBola", (0, 0, 0), (0.30, 0.28, 0.27), M["cat"], parent=cat_head)
sphere("GatoFocinho", (0.24, 0, -0.07), (0.14, 0.15, 0.11), M["cream"], parent=cat_head)
sphere("GatoNariz", (0.36, 0, -0.03), (0.045, 0.05, 0.04), M["pink"], parent=cat_head, seg=10)
for sgn, nm in [(1, "E"), (-1, "D")]:
    sphere(f"GatoOlho{nm}", (0.22, 0.14*sgn, 0.07), (0.045, 0.045, 0.06), M["black"], parent=cat_head, seg=10)
    cone(f"GatoOrelha{nm}", (-0.05, 0.18*sgn, 0.28), 0.13, 0.28, M["cat"], parent=cat_head,
         rot=(math.radians(-12*sgn), 0, 0), verts=12)
    cone(f"GatoOrelhaIn{nm}", (-0.02, 0.18*sgn, 0.27), 0.07, 0.18, M["pink"], parent=cat_head,
         rot=(math.radians(-12*sgn), 0, 0), verts=10)
    cyl(f"GatoPerna{nm}", (0.30, 0.16*sgn, 0.18), 0.08, 0.36, M["cat"], parent=cat, verts=10)
    sphere(f"GatoPata{nm}", (0.38, 0.16*sgn, 0.05), (0.12, 0.09, 0.06), M["cream"], parent=cat, seg=10)
cat_tail = empty("GatoRaboPivot", (-0.38, 0.18, 0.10), parent=cat)
for i in range(4):  # rabo enrolado ao lado, ponta balança
    a = i * 0.55
    sphere(f"GatoRabo{i}", (-0.18*math.sin(a), 0.30*math.sin(a*0.8) + i*0.05, 0.05 + i*0.03),
           (0.09, 0.09, 0.08), M["cat2"] if i == 3 else M["cat"], parent=cat_tail, seg=10)
for f in range(1, FRAMES + 1, 12):
    key(cat_tail, f, rot=(0, 0, math.radians(10 if (f // 12) % 2 == 0 else -8)))
key(cat, 1, loc=(1.15, -2.55, 0)); key(cat, 55, loc=(1.15, -2.55, 0))
key(cat, 63, loc=(1.15, -2.55, 0.30)); key(cat, 71, loc=(1.15, -2.55, 0))
key(cat, FRAMES, loc=(1.15, -2.55, 0))
key(cat_head, 1, rot=(0, 0, 0)); key(cat_head, 45, rot=(0, math.radians(-6), math.radians(-8)))
key(cat_head, 90, rot=(0, math.radians(4), math.radians(7))); key(cat_head, FRAMES, rot=(0, 0, 0))

# ---------- noite (grupo "Noite": app mostra/esconde + escurece luz/fundo) ----------
night = empty("Noite", (0, 0, 0))
sphere("Lua", (3.6, 5.2, 5.0), (0.55, 0.55, 0.55), M["moon"], parent=night)
sphere("LuaSombra", (3.85, 5.05, 5.15), (0.48, 0.48, 0.48), M["cat2"], parent=night)
for i in range(42):
    a = random.uniform(-1.1, 1.1); z = random.uniform(3.2, 6.4)
    s = sphere(f"Estrela{i}", (6.5*math.sin(a), 5.6, z), (0.05, 0.05, 0.05), M["star"], parent=night, seg=8)
    f0 = random.randint(1, 60)
    key(s, f0, scale=(1, 1, 1)); key(s, f0 + 30, scale=(1.7, 1.7, 1.7)); key(s, FRAMES, scale=(1, 1, 1))
for i in range(9):  # vaga-lumes
    cx, cy = random.uniform(-3.4, 3.6), random.uniform(-3.0, 2.6)
    ff = sphere(f"VagaLume{i}", (cx, cy, 0.8), (0.055, 0.055, 0.055), M["firefly"], parent=night, seg=8)
    ph = random.uniform(0, math.tau)
    for f in (1, 30, 60, 90, FRAMES):
        t = (f - 1) / FRAMES * math.tau + ph
        key(ff, f, loc=(cx + 0.55*math.sin(t), cy + 0.45*math.cos(t*0.8), 0.8 + 0.35*math.sin(t*1.7)))
for _o in [night] + list(night.children_recursive):
    _o.hide_render = True   # still/loop padrão = dia; app alterna visibilidade no GLB

# ---------- render ----------
scene.render.resolution_x = 540
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.film_transparent = False
try:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError:
    scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 16
scene.view_settings.view_transform = "Standard"

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "cena_cozy.blend"))

# still dia no frame do pulinho/flores abertas
scene.frame_set(75)
scene.render.filepath = os.path.join(OUT, "render", "still_v2.png")
bpy.ops.render.render(write_still=True)
print("STILL_OK engine=", scene.render.engine)

# still noite: mostra grupo Noite, escurece céu/sol
for _o in [night] + list(night.children_recursive): _o.hide_render = False
bg.inputs[0].default_value = (0.05, 0.09, 0.22, 1)
bg.inputs[1].default_value = 0.35
sun.data.energy = 0.55
sun.data.color = (0.65, 0.75, 1.0)
scene.render.filepath = os.path.join(OUT, "render", "still_v2_noite.png")
bpy.ops.render.render(write_still=True)
print("STILL_NOITE_OK")
# volta ao dia e esconde Noite para o GLB nascer em modo dia (app alterna)
for _o in [night] + list(night.children_recursive): _o.hide_render = True
bg.inputs[0].default_value = (0.62, 0.80, 0.92, 1)
bg.inputs[1].default_value = 0.55
sun.data.energy = 3.2
sun.data.color = (1.0, 0.88, 0.72)

# exporta glTF com animações (integração app: Three.js / model-viewer / Unity)
bpy.ops.export_scene.gltf(
    filepath=os.path.join(OUT, "cena_cozy.glb"),
    export_format="GLB",
    export_animations=True,
    export_frame_range=True,
)
print("GLTF_OK")
print("OBJETOS:", len(bpy.data.objects))
