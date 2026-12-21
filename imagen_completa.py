from PIL import Image, ImageDraw, ImageFont
import random, math, os
W,H=1600,1050
img=Image.new('RGB',(W,H),(24,28,34)); d=ImageDraw.Draw(img,'RGBA')
def font(s,b=False):
    rutas=[
        'C:/Windows/Fonts/arialbd.ttf' if b else 'C:/Windows/Fonts/arial.ttf',
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    ]
    for ruta in rutas:
        try:
            return ImageFont.truetype(ruta,s)
        except:
            pass
    return ImageFont.load_default()
# fondo pixel
rng=random.Random(7)
for _ in range(900):
    x,y=rng.randrange(W),rng.randrange(H); c=rng.choice([(31,37,45),(20,24,30),(38,45,54)])
    d.rectangle([x,y,x+5,y+5],fill=c)
d.text((55,35),'GRANJA DE MOBS',font=font(54,True),fill=(245,245,245),stroke_width=2,stroke_fill=(0,0,0))
d.text((58,102),'Medio juego  •  Media-alta  •  Skyblock y Survival  •  1 tolva',font=font(25),fill=(170,220,255))

def cobble(x,y,s,seed=0,base=(116,116,116)):
    r=random.Random(seed)
    d.rectangle([x,y,x+s-1,y+s-1],fill=base,outline=(45,45,45),width=2)
    # piedras redondeadas tipo cobble
    cells=[(2,2,15,11),(17,2,29,12),(4,14,17,25),(19,15,30,27),(2,27,14,30)]
    for a,b,c,e in cells:
        shade=r.choice([-18,-8,0,10,18]); col=tuple(max(0,min(255,v+shade)) for v in base)
        d.rounded_rectangle([x+a*s//32,y+b*s//32,x+c*s//32,y+e*s//32],radius=max(2,s//10),fill=col,outline=(58,58,58),width=1)
    d.line([x+2,y+2,x+s-3,y+2],fill=(190,190,190),width=2)

def water(x,y,s,seed=0):
    d.rectangle([x,y,x+s-1,y+s-1],fill=(38,92,210),outline=(18,48,120),width=2)
    for i in range(3):
        yy=y+7+i*9
        pts=[(x+3+j*5,yy+math.sin(j*1.4+seed)*2) for j in range(6)]
        d.line(pts,fill=(115,190,255),width=3)

def slab(x,y,s):
    cobble(x,y,s,99,(128,128,128)); d.rectangle([x,y+s//2,x+s-1,y+s-1],fill=(72,72,72))

# panel vista arriba
x0,y0,tile=55,165,34
d.rounded_rectangle([35,145,720,850],radius=18,fill=(13,17,22),outline=(90,105,120),width=3)
d.text((55,158),'VISTA DESDE ARRIBA — piso de la caja',font=font(27,True),fill=(255,255,255))
# grid 18: pared exterior + interior16
for r in range(18):
    for c in range(18):
        x,y=x0+c*tile,y0+45+r*tile
        if r in (0,17) or c in (0,17): cobble(x,y,tile,r*18+c,(96,96,96))
        else:
            ir,ic=r-1,c-1
            if ir in (7,8) and ic in (7,8):
                d.rectangle([x,y,x+tile-1,y+tile-1],fill=(5,5,8),outline=(220,55,55),width=3)
            elif ir in (7,8) or ic in (7,8):
                water(x,y,tile,r+c)
                # Trampilla abierta sobre el agua, pegada al borde de la plataforma.
                # Son 56: 14 por cada plataforma de 7x7.
                if not (ir in (7,8) and ic in (7,8)):
                    d.rectangle([x+3,y+3,x+tile-4,y+tile-4],fill=(166,112,58,190),outline=(82,52,25),width=2)
                    for k in range(1,4):
                        d.line([x+3+k*(tile-6)//4,y+4,x+3+k*(tile-6)//4,y+tile-5],fill=(92,58,28),width=2)
            else: cobble(x,y,tile,r*18+c)
# flechas agua al centro
cx,cy=x0+9*tile,y0+45+9*tile
for dx,dy in [(0,-205),(0,205),(-205,0),(205,0)]:
    d.line([cx+dx,cy+dy,cx+dx//4,cy+dy//4],fill=(255,220,80),width=7)
    ang=math.atan2(-dy,-dx)
    for da in (-.55,.55): d.line([cx+dx//4,cy+dy//4,cx+dx//4+28*math.cos(ang+da),cy+dy//4+28*math.sin(ang+da)],fill=(255,220,80),width=7)
d.rounded_rectangle([55,828,690,875],radius=10,fill=(35,45,58))
d.text((72,836),'Gris cobble · Café trampillas · Azul agua · Negro hueco',font=font(20),fill=(235,240,245))

# panel corte lateral
d.rounded_rectangle([755,145,1120,875],radius=18,fill=(13,17,22),outline=(90,105,120),width=3)
d.text((780,158),'CORTE DE LADO',font=font(27,True),fill=(255,255,255))
# techo
for i in range(9): slab(790+i*34,215,34)
d.text((790,255),'Techo de losas 18×18',font=font(20),fill=(220,225,230))
# caja oscura
for yy in (292,326):
    cobble(790,yy,34,yy); cobble(1062,yy,34,yy+1)
    d.rectangle([824,yy,1061,yy+33],fill=(8,10,14))
for i in range(3): cobble(824+i*34,326,34,i)
water(926,326,34); water(960,326,34)
for i in range(3): cobble(994+i*34,326,34,i+5)
d.rectangle([926,292,994,325],fill=(8,10,14))
d.text((838,292),'OSCURO',font=font(21,True),fill=(255,210,80))
d.text((790,370),'Paredes: 2 de alto',font=font(20),fill=(220,225,230))
# tubo: se dibujan los 22 bloques reales de caída, uno por uno
# Cada nivel mide 16 pixeles de alto para que quepan los 22.
for i in range(22):
    yy=398+i*15
    cobble(910,yy,16,i+30)
    cobble(942,yy,16,i+50)
    d.rectangle([926,yy,941,yy+14],fill=(5,7,10))
    # número de cada bloque, del 1 arriba al 22 abajo
    d.text((884,yy+1),str(i+1),font=font(12,True),fill=(255,210,150),anchor='ra')
    d.line([890,yy+8,906,yy+8],fill=(255,210,150),width=1)
d.line([934,390,934,745],fill=(255,90,90),width=4)
d.polygon([(934,758),(922,736),(946,736)],fill=(255,90,90))
d.text((972,545),'Caída\n22 bloques',font=font(24,True),fill=(255,180,180),spacing=5)
d.text((972,610),'contados\nuno por uno',font=font(18),fill=(220,225,230),spacing=4)
# cuarto matar
for i in range(5): cobble(858+i*34,750,34,i+80)
for yy in (784,818): cobble(858,yy,34,yy); cobble(994,yy,34,yy+2)
d.rectangle([892,784,993,851],fill=(25,28,32))
# tolva y cofre
d.polygon([(910,792),(958,792),(945,820),(923,820)],fill=(105,105,112),outline=(40,40,45))
d.rectangle([928,820,940,840],fill=(80,80,88))
d.rectangle([958,812,992,846],fill=(150,96,38),outline=(70,42,16),width=3); d.line([958,824,992,824],fill=(70,42,16),width=3); d.rectangle([971,820,979,832],fill=(220,190,90))
d.text((780,852),'Abajo: tolva + cofre',font=font(19),fill=(220,225,230))

# materiales
d.rounded_rectangle([1155,145,1565,875],radius=18,fill=(245,240,225),outline=(90,105,120),width=3)
d.text((1185,165),'MATERIALES',font=font(34,True),fill=(35,35,35))
items=[
 ('cobble','Cobble total','758 bloques','11 stacks + 54'),
 ('slab','Losas del techo','324 losas','salen de 162 cobble'),
 ('water','Cubetas de agua','8 fuentes','para los canales'),
 ('trap','Trampillas','56 · 42 troncos','14 por plataforma · 168 tablas'),
 ('hopper','Tolva','1','la que ya tienes'),
 ('chest','Cofre','1 · 2 troncos','para el botín'),
]
y=225
for kind,name,qty,note in items:
    x=1190
    if kind=='cobble': cobble(x,y,58,3)
    elif kind=='slab': slab(x,y,58)
    elif kind=='water': water(x,y,58)
    elif kind=='trap':
        d.rectangle([x,y,x+57,y+57],fill=(160,112,58),outline=(80,52,25),width=4)
        for i in range(1,4): d.line([x+i*14,y,x+i*14,y+57],fill=(90,58,28),width=3)
    elif kind=='hopper':
        d.polygon([(x+5,y+5),(x+53,y+5),(x+38,y+38),(x+20,y+38)],fill=(110,110,118),outline=(45,45,50)); d.rectangle([x+23,y+38,x+35,y+55],fill=(85,85,92))
    else:
        d.rectangle([x+3,y+8,x+55,y+55],fill=(160,102,40),outline=(75,45,18),width=4); d.line([x+3,y+24,x+55,y+24],fill=(75,45,18),width=4); d.rectangle([x+25,y+20,x+34,y+34],fill=(225,195,95))
    d.text((1270,y-2),name,font=font(24,True),fill=(35,35,35))
    d.text((1270,y+28),qty,font=font(23),fill=(25,85,150))
    d.text((1270,y+56),note,font=font(18),fill=(95,95,95))
    y+=94
d.rounded_rectangle([1185,800,1535,858],radius=12,fill=(255,225,150),outline=(190,140,40),width=2)
d.text((1202,808),'12 stacks de cobble y\n44 troncos de madera.',font=font(21,True),fill=(80,55,10),spacing=4)
d.text((55,990),'Hecho con Python + Pillow desde los datos de tu plano.py',font=font(22),fill=(165,175,190))
img.save('granja_mobs.png')
print('Imagen guardada: granja_mobs.png')
