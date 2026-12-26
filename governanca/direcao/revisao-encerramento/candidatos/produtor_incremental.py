"""Produtor candidato E03; somente dados apurados, sem acesso à ficha."""
import json, hashlib, re, copy
from decimal import Decimal
from uuid import UUID

def canonical(x):
    # Perfil próprio: UTF-8, chaves ordenadas, sem espaços, números inteiros seguros.
    def check(v):
        if v is None or type(v) in (str,bool): return
        if type(v) is int and abs(v)<=9007199254740991: return
        if type(v) is list:
            for a in v: check(a)
            return
        if type(v) is dict and all(type(k) is str for k in v):
            for a in v.values(): check(a)
            return
        raise ValueError("tipo não canônico")
    check(x)
    return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")

def digest(x): return hashlib.sha256(canonical(x)).hexdigest()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def string(x): return isinstance(x,str) and bool(x.strip())
def keys(x, fields): require(type(x) is dict and set(x)==set(fields.split()),"campos inválidos")
def unique(xs): return len(xs)==len(set(xs))
def integer(x): return type(x) is int
def positive(x): return integer(x) and x>0
def decimal(x): return isinstance(x,str) and re.fullmatch(r"(0|[1-9][0-9]*)(\.[0-9]+)?",x) is not None
def causal(p,e):
    t=p["targets"][e["target"]]
    return digest([p["campaign"],p["session"],e["occurrence"],e["slot"],t["service"],t["scope"],t["technical_id"]])
def semantic(e):
    return digest({k:v for k,v in e.items() if k not in ("order","proof","target")})
def validate(p, expected=None, prior=None):
    keys(p,"schema package_id campaign session cutoff author authorization binding_commit targets sources cp10_ref package_dependencies external_effects effects empty_proof hash")
    require(p["schema"]=="1.0-candidate","versão")
    require(str(UUID(p["campaign"]))==p["campaign"],"UUID não canônico")
    require(all(string(p[k]) for k in ("package_id","session","cutoff","author","authorization","cp10_ref")),"identidade")
    require(re.fullmatch("[0-9a-f]{40}",p["binding_commit"]) is not None,"commit")
    require(p["hash"]==digest({k:v for k,v in p.items() if k!="hash"}),"hash")
    if expected is not None:
        require(all(p[k]==v for k,v in expected.items()),"vínculo divergente")
    require(type(p["sources"]) is dict and set(p["sources"])=={"CP4","CP5"} and all(string(v) for v in p["sources"].values()),"fontes")
    require(type(p["targets"]) is dict and bool(p["targets"]),"alvos")
    for t in p["targets"].values():
        keys(t,"character technical_id service scope base_revision")
        require(all(string(v) for v in t.values()),"base ou vínculo pendente")
        require(t["scope"]==p["campaign"],"escopo")
    require(unique([(t["service"],t["scope"],t["technical_id"]) for t in p["targets"].values()]),"alvo duplicado")
    for k in ("package_dependencies","external_effects"):
        require(type(p[k]) is list and all(string(v) for v in p[k]) and unique(p[k]),"dependências")
    require(type(p["effects"]) is list,"efeitos")
    require(bool(p["effects"]) or string(p["empty_proof"]),"vazio sem prova")
    require(not set(p["external_effects"]) & {e["id"] for e in p["effects"]},"dependência externa interna")
    seen=set(); prior=prior or {}; statuses={}
    for i,e in enumerate(p["effects"],1):
        keys(e,"id occurrence slot proof order dependencies target category operation params preconditions rule authorization state")
        require(e["target"] in p["targets"] and all(string(e[k]) for k in ("occurrence","slot","proof","rule","authorization")),"causa/prova")
        require(e["id"]==causal(p,e) and e["id"] not in seen,"causa duplicada")
        require(integer(e["order"]) and e["order"]==i and e["state"]=="apurado_nao_aplicado","ordem/estado")
        require(type(e["dependencies"]) is list and unique(e["dependencies"]) and all(x in seen or x in p["external_effects"] for x in e["dependencies"]),"dependência ausente")
        require(type(e["preconditions"]) is dict and bool(e["preconditions"]),"precondições")
        a=e["params"]; op=(e["category"],e["operation"])
        if op==("xp","credit"):
            keys(a,"amount unit"); require(positive(a["amount"]) and a["unit"]=="XP","XP")
        elif op==("finance","delta"):
            keys(a,"amount unit"); require(integer(a["amount"]) and a["amount"]!=0 and a["unit"] in ("PC","PP","PO","PL"),"finanças")
        elif op==("inventory","add"):
            keys(a,"item_id quantity weight_lb value_po"); require(string(a["item_id"]) and positive(a["quantity"]) and decimal(a["weight_lb"]) and decimal(a["value_po"]),"item")
            require(Decimal(a["weight_lb"])>0 and Decimal(a["value_po"])>0,"peso/valor exige revisão")
        elif op in (("inventory","remove"),("consumable","use")):
            keys(a,"item_id quantity"); require(string(a["item_id"]) and positive(a["quantity"]),"quantidade")
        elif op==("equipment","set"):
            keys(a,"slot item_id"); require(string(a["slot"]) and (a["item_id"] is None or string(a["item_id"])),"equipagem")
        elif op==("spell","record"):
            keys(a,"spell_id book_id"); require(all(string(v) for v in a.values()),"magia")
        elif op==("condition","set"):
            keys(a,"condition_id active"); require(string(a["condition_id"]) and type(a["active"]) is bool,"condição")
        elif op==("characteristic","delta"):
            keys(a,"attribute amount"); require(a["attribute"] in ("STR","DEX","CON","INT","WIS","CHA") and integer(a["amount"]) and a["amount"]!=0,"atributo")
        else: raise ValueError("operação não admitida")
        key=e["id"]
        if key in prior:
            require(prior[key]==semantic(e),"causa divergente")
            statuses[e["id"]]="referencia_ja_conhecida"
        else: statuses[e["id"]]="novo"
        seen.add(e["id"])
    return statuses

def produce(envelope,effects):
    p=copy.deepcopy(envelope); p["effects"]=copy.deepcopy(effects)
    for i,e in enumerate(p["effects"],1):
        e["order"]=i; e["id"]=causal(p,e)
    p["hash"]=digest(p); validate(p); return p

def load(raw):
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,"chave JSON duplicada"); d[k]=v
        return d
    p=json.loads(raw,object_pairs_hook=pairs); validate(p); return p
