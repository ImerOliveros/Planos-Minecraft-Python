from PIL import Image, ImageDraw, ImageFont
import random, math, os
# Guarda las imágenes en una carpeta 'granjas' junto a este archivo .py
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'granjas')
os.makedirs(OUT,exist_ok=True)
def font(s,b=False):
    for r in [('C:/Windows/Fonts/arialbd.ttf' if b else 'C:/Windows/Fonts/arial.ttf'),('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]:
        try:return ImageFont.truetype(r,s)
        except:pass
    return ImageFont.load_default()

def block(d,x,y,s,kind,seed=0):
    r=random.Random(seed)
    colors={'cobble':(116,116,116),'wall':(92,92,92),'water':(38,92,210),'lava':(235,92,18),'sand':(219,205,160),'dirt':(134,96,67),'farmland':(96,62,38),'cane':(105,190,72),'crop':(92,170,62),'wheat':(218,190,74),'cactus':(48,132,62),'glass':(180,225,235),'wood':(160,112,58),'spawner':(45,55,65),'hole':(8,8,10),'grass':(92,160,72),'stone':(128,128,128),'sapling':(134,96,67),'leaves':(52,122,52),'log':(104,78,46),'fence':(160,112,58),'egg':(240,235,220),'chicken':(245,245,245)}
    base=colors.get(kind,(150,150,150)); d.rectangle([x,y,x+s-1,y+s-1],fill=base,outline=(42,42,46),width=2)
    if kind in ('cobble','wall','stone'):
        for a,b,c,e in [(2,2,15,11),(17,2,29,12),(4,14,17,25),(19,15,30,27)]:
            sh=r.choice([-16,-7,0,10,17]); col=tuple(max(0,min(255,v+sh)) for v in base)
            d.rounded_rectangle([x+a*s//32,y+b*s//32,x+c*s//32,y+e*s//32],radius=max(2,s//10),fill=col,outline=(58,58,58))
    elif kind=='water':
        for i in range(3):
            yy=y+7+i*9; d.line([(x+3+j*5,yy+math.sin(j*1.4+seed)*2) for j in range(6)],fill=(115,190,255),width=3)
    elif kind=='lava':
        for i in range(4):
            ex=x+4+r.randrange(max(2,s-18)); ey=y+4+r.randrange(max(2,s-18)); d.ellipse([ex,ey,ex+10,ey+10],fill=(255,190,45))
    elif kind in ('cane','crop','wheat','cactus'):
        if kind=='cactus': d.rounded_rectangle([x+s//3,y+3,x+2*s//3,y+s-4],radius=6,fill=(42,145,66),outline=(25,90,42),width=2)
        else:
            for i in range(5):
                xx=x+5+i*(s-10)//4; d.line([xx,y+s-4,xx+(i%2)*4-2,y+5],fill=(235,220,120) if kind=='wheat' else (45,125,45),width=3)
    elif kind=='spawner':
        d.rectangle([x+5,y+5,x+s-6,y+s-6],outline=(130,160,180),width=3)
        for i in range(3):d.line([x+5,y+10+i*8,x+s-6,y+10+i*8],fill=(90,115,135),width=2)
        d.ellipse([x+s//2-5,y+s//2-5,x+s//2+5,y+s//2+5],fill=(255,120,40))
    elif kind=='glass': d.line([x+5,y+s-6,x+s-8,y+5],fill=(240,255,255),width=3)
    elif kind=='wood':
        for i in range(1,4):d.line([x+i*s//4,y,x+i*s//4,y+s],fill=(92,58,28),width=2)
    elif kind=='fence':
        d.rectangle([x,y,x+s-1,y+s-1],fill=(70,52,34))
        for xx in (x+s//5,x+3*s//5): d.rectangle([xx,y+3,xx+s//5,y+s-4],fill=(176,126,66),outline=(92,58,28),width=2)
        d.rectangle([x+2,y+s//3,x+s-3,y+s//3+5],fill=(176,126,66),outline=(92,58,28),width=2)
    elif kind=='egg':
        d.rectangle([x,y,x+s-1,y+s-1],fill=(92,160,72))
        d.ellipse([x+s//3,y+s//5,x+2*s//3,y+4*s//5],fill=(248,242,225),outline=(190,175,150),width=2)
    elif kind=='chicken':
        d.rectangle([x,y,x+s-1,y+s-1],fill=(92,160,72))
        d.ellipse([x+6,y+s//3,x+s-7,y+4*s//5],fill=(250,250,250),outline=(170,170,170),width=2)
        d.ellipse([x+s//2-6,y+5,x+s//2+7,y+s//3+4],fill=(250,250,250),outline=(170,170,170),width=2)
        d.polygon([(x+s//2+6,y+s//4),(x+s-4,y+s//4+4),(x+s//2+6,y+s//4+8)],fill=(245,160,40))
        d.ellipse([x+s//2+1,y+s//5,x+s//2+5,y+s//5+4],fill=(20,20,20))
    elif kind=='sapling':
        d.line([x+s//2,y+s-6,x+s//2,y+s//2],fill=(92,58,28),width=4)
        for dx,dy in [(-9,-4),(0,-11),(9,-4),(-6,3),(6,3)]:
            d.ellipse([x+s//2+dx-7,y+s//2+dy-7,x+s//2+dx+7,y+s//2+dy+7],fill=(72,170,72),outline=(38,105,38),width=2)
    elif kind=='leaves':
        for i in range(14):
            ex=x+3+r.randrange(max(2,s-12)); ey=y+3+r.randrange(max(2,s-12))
            d.ellipse([ex,ey,ex+9,ey+9],fill=r.choice([(38,105,38),(72,160,72),(52,130,52)]))
    elif kind=='log':
        for i in range(1,4):d.line([x+i*s//4,y,x+i*s//4,y+s],fill=(70,50,28),width=3)
        d.rectangle([x+4,y+4,x+s-5,y+s-5],outline=(70,50,28),width=2)

def poster(filename,title,subtitle,grid,legend,side_title,side_lines,materials,note,side_grid=None,side_caption=''):
    W,H=1500,980; img=Image.new('RGB',(W,H),(24,28,34)); d=ImageDraw.Draw(img,'RGBA'); rng=random.Random(4)
    for _ in range(700):
        x,y=rng.randrange(W),rng.randrange(H); d.rectangle([x,y,x+5,y+5],fill=rng.choice([(31,37,45),(20,24,30),(38,45,54)]))
    d.text((50,32),title,font=font(50,True),fill=(245,245,245),stroke_width=2,stroke_fill=(0,0,0))
    d.text((53,96),subtitle,font=font(24),fill=(170,220,255))
    rows=len(grid); cols=max(len(r) for r in grid); tile=min(58,600//cols,600//rows); gw,gh=cols*tile,rows*tile; x0=55+(620-gw)//2; y0=205+(600-gh)//2
    d.rounded_rectangle([35,145,700,875],radius=18,fill=(13,17,22),outline=(90,105,120),width=3)
    d.text((55,160),'VISTA DESDE ARRIBA',font=font(27,True),fill=(255,255,255))
    mp={'#':'wall','P':'cobble','~':'water','L':'lava','S':'sand','D':'dirt','F':'farmland','C':'cane','V':'crop','W':'wheat','K':'cactus','G':'glass','M':'wood','@':'spawner','X':'hole','.':'grass','T':'sapling','H':'leaves','O':'log','=':'fence','E':'egg','N':'chicken'}
    for r,row in enumerate(grid):
        for c,ch in enumerate(row): block(d,x0+c*tile,y0+r*tile,tile,mp.get(ch,'stone'),r*31+c)
    d.rounded_rectangle([55,818,680,862],radius=10,fill=(35,45,58)); d.text((72,829),legend,font=font(19),fill=(235,240,245))
    # corte / funcionamiento
    d.rounded_rectangle([730,145,1045,875],radius=18,fill=(13,17,22),outline=(90,105,120),width=3)
    d.text((755,160),side_title,font=font(23 if len(side_title)>14 else 27,True),fill=(255,255,255))
    if side_grid:
        sr=len(side_grid); sc=max(len(r) for r in side_grid); st=min(46,260//sc,430//sr)
        sx=745+(285-sc*st)//2; sy=215
        for r,row in enumerate(side_grid):
            for c,ch in enumerate(row):
                if ch!=' ': block(d,sx+c*st,sy+r*st,st,mp.get(ch,'stone'),900+r*31+c)
        d.multiline_text((755,sy+sr*st+18),side_caption,font=font(21),fill=(230,235,240),spacing=5)
    else:
        y=225
        for kind,text in side_lines:
            if kind: block(d,760,y,54,kind,y)
            d.multiline_text((830,y+2),text,font=font(21),fill=(230,235,240),spacing=4)
            y+=112
    # materiales
    d.rounded_rectangle([1075,145,1465,875],radius=18,fill=(245,240,225),outline=(90,105,120),width=3)
    d.text((1105,165),'MATERIALES',font=font(34,True),fill=(35,35,35)); y=225
    for kind,name,qty,detail in materials:
        block(d,1110,y,56,kind,y); d.text((1185,y-2),name,font=font(23,True),fill=(35,35,35)); d.text((1185,y+27),qty,font=font(22),fill=(25,85,150)); d.text((1185,y+54),detail,font=font(17),fill=(95,95,95)); y+=100
    d.rounded_rectangle([1105,790,1435,855],radius=12,fill=(255,225,150),outline=(190,140,40),width=2)
    d.multiline_text((1122,800),note,font=font(20,True),fill=(80,55,10),spacing=4)
    d.text((50,925),'Hecho con Python + Pillow',font=font(21),fill=(165,175,190))
    path=os.path.join(OUT,filename); img.save(path); print(path)

# Generador de cobble / lava
poster('generador_cobble.png','GENERADOR DE COBBLE','Inicio · Fácil · Skyblock esencial / Survival opcional',
['#######','#~~P LL#'.replace(' ',''),'#~~P LL#'.replace(' ',''),'#~~P LL#'.replace(' ',''),'###.###'],
'Azul agua · Gris cobble · Naranja lava · Verde donde te paras',
'CÓMO FUNCIONA',[('water','El agua corre\npor su canal'),('lava','La lava baja\npor el otro lado'),('cobble','Se forma cobble\nen el centro'),('wood','Picas desde el\npunto seguro'),('hole','No te pongas\nsobre la lava')],
[('cobble','Cobble','1 stack','para la estructura'),('water','Cubeta de agua','1','fuente del canal'),('lava','Cubeta de lava','1','la de tu granja'),('wood','Carteles / losas','4','separan los flujos'),('stone','Pico','1','mejor con Eficiencia')],
'Primero asegura el agua.\nLa lava va al final.',side_grid=['#~PL#','#~PL#','#~PL#','#####'],side_caption='Corte de lado:\nagua | cobble | lava.\nPicas el cobble del\ncentro y se vuelve\na formar.')

# Granja de árboles
grid=['#########','#DDDDDDD#','#DTDDDTD#','#DDDDDDD#','#DDDDDDD#','#DDDDDDD#','#DTDDDTD#','#DDDDDDD#','#########']
poster('granja_arboles.png','GRANJA DE ÁRBOLES','Inicio · Fácil · Skyblock esencial / Survival opcional',grid,
'Café tierra · Verde brote · Gris borde cobble','CÓMO SE COSECHA',[('sapling','Planta el brote\nsobre tierra'),('leaves','Deja espacio libre\narriba, sin techo'),('log','Corta todo\nel tronco'),('leaves','Las hojas caen solas:\nbrotes y manzanas'),('wood','Madera para cofres\ny trampillas')],
[('dirt','Tierra','49','plataforma 7×7'),('sapling','Brotes','4','uno en cada cuadro'),('cobble','Cobble','32','borde 9×9'),('wood','Antorchas','4','luz en esquinas'),('log','Hacha','1','para talar')],
'Guarda siempre 1 brote\nde repuesto en un cofre.',side_grid=[' HHH ','HHHHH','HHOHH','  O  ','  O  ','##D##'],side_caption='Corte de lado:\ntronco sobre tierra,\nhojas arriba y borde\nde cobble al mismo\nnivel de la tierra.')

# Spawner de vacas
grid=['###########','#PPP~~~PPP#','#PPP~~~PPP#','#PPP~~~PPP#','#~~~XXX~~~#','#~~~X@X~~~#','#~~~XXX~~~#','#PPP~~~PPP#','#PPP~~~PPP#','#PPP~~~PPP#','###########']
poster('spawner_vacas.png','SPAWNER DE VACAS','Medio juego · Media · Skyblock y Survival (spawner fijo)',grid,
'Esquinas piso · Agua empuja al centro · Negro hueco','CORTE / USO',[('spawner','Spawner en alto\nal centro'),('water','El agua empuja\nlas vacas'),('hole','Caen al punto\nde golpeo'),('wood','Puerta o losa\npara pegar seguro'),('cobble','Cuarto oscuro\ny cerrado')],
[('cobble','Cobble','8-10 stacks','cuarto 11×11'),('water','Cubetas de agua','4','canales al centro'),('wood','Puerta / valla','1-2','acceso seguro'),('stone','Losas','8','punto de golpeo'),('spawner','Spawner','1','el de vacas')],
'Déjalo cerca de la base:\nsolo trabaja si estás cerca.',side_grid=['  @  ','     ','P~~~P','##X##','  X  ',' M M '],side_caption='Corte de lado:\nspawner en alto, agua\nen el piso, hueco al\ncentro y abajo el\npunto de golpeo.')

# Caña de azúcar
grid=['###########','#PPPPPPPPP#','#CCCCCCCCC#','#~~~~~~~~~#','#CCCCCCCCC#','#PPPPPPPPP#','###########']
poster('granja_cana.png','GRANJA DE CAÑA','Inicio · Fácil · Skyblock y Survival',grid,
'Verde caña sobre arena · Azul agua al centro','CÓMO SE COSECHA',[('cane','Crece 3 de alto\njunto al agua'),('sand','Arena o tierra\nbajo cada caña'),('water','Un canal riega\nlas dos filas'),('wood','Cosecha dejando\n1 bloque abajo'),('cobble','Borde para que\nno caiga al vacío')],
[('cane','Caña de azúcar','18','para empezar'),('sand','Arena / tierra','18','una por caña'),('water','Cubeta de agua','1','fuente al centro'),('cobble','Cobble','1 stack','borde y piso'),('wood','Cofre','1','guardar cosecha')],
'No rompas el bloque\nde abajo al cosechar.',side_grid=['C   C','C   C','C   C','S ~ S','#####'],side_caption='Corte de lado:\ncaña de 3 de alto\nsobre arena y agua\na nivel de la arena.\nCosecha los 2 de arriba.')

# Cultivos
grid=[]
for r in range(9):
    row=''
    for c in range(9):
        if r in(0,8) or c in(0,8):row+='#'
        elif r==4 and c==4:row+='~'
        elif r<4 and c<4:row+='W'
        elif r<4:row+='V'
        elif c<4:row+='V'
        else:row+='W'
    grid.append(row)
poster('granja_cultivos.png','GRANJA DE CULTIVOS','Inicio · Fácil · Skyblock y Survival · 7×7, borde 9×9',grid,
'Amarillo trigo · Verde cultivos · Azul agua','CÓMO FUNCIONA',[('water','El agua central\nriega 4 bloques'),('farmland','Tierra arada\ncon azada'),('wheat','Trigo, papa,\nzanahoria, etc.'),('wood','Luz para crecer\nde noche'),('cobble','Borde contra\ncaídas y mobs')],
[('dirt','Tierra','48','para arar'),('water','Cubeta de agua','1','centro del 7×7'),('wheat','Semillas / cultivos','48','según lo que siembres'),('wood','Antorchas','4','luz en esquinas'),('cobble','Cobble','1 stack','borde del cuadro')],
'Una sola agua alcanza\npara todo el 7×7.',side_grid=['W V W','F~F~F','#####'],side_caption='Corte de lado:\ncultivo de 1 de alto\nsobre tierra arada y\nagua a ese mismo nivel,\nal centro del 7×7.')

# Granja de gallinas (huevos, sin tolva)
grid=['=======','=.....=','=.N.N.=','=..E..=','=.N.N.=','=.....=','===M===']
poster('granja_gallinas.png','GRANJA DE GALLINAS','Inicio · Fácil · Skyblock y Survival · Sin tolva',grid,
'Valla alrededor · Pasto adentro · Gallinas y huevo al centro','CÓMO FUNCIONA',[('chicken','Las gallinas ponen\nhuevos solas'),('egg','Recoge los huevos\na mano del corral'),('wheat','Críalas con semillas\nde tu granja'),('fence','Valla de 1 de alto:\nno se salen'),('wood','Cofre afuera para\nguardar huevos')],
[('fence','Vallas','23','corral 7×7'),('wood','Puerta de valla','1','entrada del corral'),('grass','Tierra con pasto','25','piso 5×5 de adentro'),('wheat','Semillas','1 stack','para criarlas'),('wood','Antorchas y cofre','4 + 1','luz y guardado')],
'No gastes tu única tolva\naquí: va en la de mobs.',side_grid=[' N N ','=   =','.....','#####'],side_caption='Corte de lado:\nvalla de 1 bloque,\ngallinas sobre pasto\ny puerta de valla\npara entrar.')

# Cactus automática
grid=['#########','#SKSKSKS#','#G.G.G.G#','#SKSKSKS#','#~~~~~~~#','#SKSKSKS#','#G.G.G.G#','#SKSKSKS#','####X####']
poster('granja_cactus.png','GRANJA DE CACTUS','Más adelante · Media · Automática · Skyblock y Survival',grid,
'Verde cactus · Arena · Vidrio · Agua','CÓMO FUNCIONA',[('cactus','El cactus crece\nhacia arriba'),('glass','Vidrio o valla\nlo rompe al crecer'),('water','Cae al canal\ny corre al centro'),('hole','Salida a tolva\ny cofre'),('sand','Cada cactus va\nsobre arena')],
[('cactus','Cactus','12','para empezar'),('sand','Arena','12','una por cactus'),('glass','Vidrio / vallas','12','brazos rompedores'),('water','Cubeta de agua','1','canal de recolección'),('cobble','Cobble','2 stacks','torre y bordes')],
'Es para después:\nprimero mobs y spawners.',side_grid=[' G K ','   K ',' G K ','  S  ','~~~~~','  X  '],side_caption='Corte de lado:\nel vidrio rompe el\ncactus cuando crece,\ncae al agua y corre\na la tolva.')
