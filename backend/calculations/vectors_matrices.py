import math


def _vector(value, name):
    if not isinstance(value, list) or not value or len(value) > 20:
        raise ValueError(f"{name} deve ser um vetor com 1 a 20 números.")
    try:
        result = [float(item) for item in value]
    except (TypeError, ValueError):
        raise ValueError(f"{name} deve conter apenas números.")
    if not all(math.isfinite(item) for item in result):
        raise ValueError(f"{name} deve conter apenas números finitos.")
    return result


def calculate_vectors(data):
    a, b = _vector(data.get("a"), "Vetor A"), _vector(data.get("b"), "Vetor B")
    if len(a) != len(b):
        raise ValueError("Os vetores A e B devem ter a mesma dimensão.")
    op = data.get("operation", "all")
    dot = sum(x*y for x, y in zip(a, b))
    result = {"a": a, "b": b, "dot": dot, "normA": math.sqrt(sum(x*x for x in a)),
              "normB": math.sqrt(sum(x*x for x in b)), "addition": [x+y for x, y in zip(a,b)],
              "subtraction": [x-y for x, y in zip(a,b)], "scalarA": _finite(data.get("scalarA", 2), "Escalar")}
    result["scalarMultiplication"] = [result["scalarA"]*x for x in a]
    result["angleDegrees"] = math.degrees(math.acos(max(-1, min(1, dot/(result["normA"]*result["normB"])))) ) if result["normA"] and result["normB"] else None
    if len(a) == 3:
        result["cross"] = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
    return result


def _finite(value, name):
    try: number = float(value)
    except (TypeError, ValueError): raise ValueError(f"{name} deve ser um número.")
    if not math.isfinite(number): raise ValueError(f"{name} deve ser finito.")
    return number


def calculate_matrices(data):
    a, b = data.get("a"), data.get("b")
    for matrix, name in ((a,"A"),(b,"B")):
        if not isinstance(matrix,list) or not matrix or len(matrix)>8 or any(not isinstance(row,list) or not row or len(row)>8 for row in matrix):
            raise ValueError(f"Matriz {name} deve ter de 1 a 8 linhas e colunas.")
        if len({len(row) for row in matrix}) != 1:
            raise ValueError(f"Matriz {name} deve ser retangular.")
    try: a,b = [[float(x) for x in row] for row in a], [[float(x) for x in row] for row in b]
    except (TypeError,ValueError): raise ValueError("As matrizes devem conter apenas números.")
    if not all(math.isfinite(x) for m in (a,b) for row in m for x in row): raise ValueError("As matrizes devem conter números finitos.")
    tr = lambda m: [list(row) for row in zip(*m)]
    result = {"a":a,"b":b,"transposeA":tr(a),"transposeB":tr(b)}
    if len(a)==len(b) and len(a[0])==len(b[0]):
        result["addition"]=[[x+y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
        result["subtraction"]=[[x-y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
    if len(a[0])==len(b):
        result["multiplication"]=[[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
    if len(a)==len(a[0]):
        result["determinantA"] = _det(a)
    if len(b)==len(b[0]):
        result["determinantB"] = _det(b)
    return result


def _det(matrix):
    if len(matrix)==1: return matrix[0][0]
    return sum((-1)**j*matrix[0][j]*_det([row[:j]+row[j+1:] for row in matrix[1:]]) for j in range(len(matrix)))


def calculate_travel(data):
    origin, destination = data.get("origin",{}), data.get("destination",{})
    lat1,lon1 = _finite(origin.get("lat"),"Latitude da origem"),_finite(origin.get("lon"),"Longitude da origem")
    lat2,lon2 = _finite(destination.get("lat"),"Latitude do destino"),_finite(destination.get("lon"),"Longitude do destino")
    if any(abs(x)>limit for x,limit in ((lat1,90),(lat2,90),(lon1,180),(lon2,180))): raise ValueError("Latitude deve estar entre −90 e 90 e longitude entre −180 e 180.")
    earth=6371.0088
    p1,p2=math.radians(lat1),math.radians(lat2)
    h=math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(math.radians(lon2-lon1)/2)**2
    direct=earth*2*math.asin(math.sqrt(h))
    mode=data.get("mode","car")
    defaults={"car":(1.25,80,"Carro"),"bus":(1.25,70,"Ônibus"),"plane":(1,800,"Avião"),"walk":(1.2,5,"A pé"),"custom":(1,80,"Personalizado")}
    if mode not in defaults: raise ValueError("Escolha um meio de transporte válido.")
    factor,speed,label=defaults[mode]
    if mode=="custom": factor=_finite(data.get("routeFactor",1),"Fator do trajeto"); speed=_finite(data.get("speed",80),"Velocidade média")
    if mode=="plane": speed=_finite(data.get("speed",800),"Velocidade média")
    if factor<1 or factor>5: raise ValueError("O fator de trajeto deve estar entre 1 e 5.")
    if speed<=0 or speed>2000: raise ValueError("A velocidade deve estar entre 0 e 2000 km/h.")
    distance=direct*factor
    return {"mode":mode,"label":label,"directKm":direct,"distanceKm":distance,"routeFactor":factor,"speedKmh":speed,"hours":distance/speed,"minutes":distance/speed*60,"explanation":"Distância geográfica calculada pela fórmula de Haversine a partir das coordenadas. O percurso por terra é uma estimativa usando um fator configurável; não consulta estradas ou trânsito em tempo real."}
