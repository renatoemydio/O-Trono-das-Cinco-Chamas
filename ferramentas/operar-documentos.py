#!/usr/bin/env python3
"""Preparar operações documentais verificáveis; sem rede ou efeitos mecânicos."""
import argparse,base64,copy,hashlib,json,re,subprocess
from pathlib import Path,PurePosixPath
import sys
if __name__=='__main__':sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from corte_conector import active_cut, connector_cut
from adocao_metodo import ENTRY, committed_file, json_object, prepare_adoption, validate_manifest_edit
from registro_ids import ROOT as REGISTRY_ROOT, Registry, campaign_for, catalogs, git_blob
from operar_registro import (ReconciliationPending, package_status, prepare as prepare_v2,
                             receipt_path, recover_receipt, semantic_request, serialize_receipt,
                             write_package)
from vinculos_ficha import validate_bindings

BANKS={'numeracao','identidades','operacoes','vinculos','pendencias'}
def sha(data):return hashlib.sha256(data).hexdigest()
def dumps(o):return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode()
def safe(root,name):
 p=PurePosixPath(name)
 if not name or p.is_absolute() or '..' in p.parts or '\\' in name or '.git' in p.parts:raise ValueError('Caminho inseguro')
 dest=root.joinpath(*p.parts)
 if not dest.resolve().is_relative_to(root.resolve()):raise ValueError('Caminho fora da raiz')
 if any(x.is_symlink() for x in [dest,*dest.parents]):raise ValueError('Link simbólico recusado')
 cut=active_cut(root)
 return cut.file(cut.head,name) if cut is not None else dest
def page_path(row):
 p=row.get('record_page')
 if not isinstance(p,dict) or not p.get('path'):raise ValueError('Registro sem página recuperável')
 return p['path']
def prepare(root,request):
 if any(a.get('kind','').startswith('identity-') for a in request.get('actions',[])):
  return prepare_v2(root,request)[0]
 return _prepare(root,request)[0]
def _prepare(root,request):
 campaign_id=campaign_for(root)
 if request.get('campaign_id')!=campaign_id:raise ValueError('Campanha incorreta')
 for k in ['cause','author','authorization','expected_commit']:
  if not isinstance(request.get(k),str) or not request[k].strip():raise ValueError('Campo obrigatório: '+k)
 if not re.fullmatch('[0-9a-f]{40}',request['expected_commit']):raise ValueError('Commit esperado inválido')
 cut=active_cut(root)
 if cut is not None:
  head=cut.head
 else:
  if not (root/'.git').exists():raise ValueError('Preparação requer Git local ou --corte-conector')
  head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
  if head!=request['expected_commit']:raise ValueError('Checkout não corresponde ao commit esperado')
  if subprocess.check_output(['git','status','--porcelain','--untracked-files=all'],cwd=root):raise ValueError('Checkout possui alterações não confirmadas')
 rp=receipt_path(request['cause'],campaign_id); fingerprint=semantic_request(request)
 recovered=recover_receipt(root,rp,request,fingerprint,head)
 if recovered is not None:
  return {},recovered[1]
 changes={}
 bank_batches={}
 def put(path,data):
  safe(root,path)
  if path in changes:raise ValueError('Alvo repetido no mesmo pacote')
  changes[path]=data
 def load_bank(bank, expected_sha256):
  if bank not in bank_batches:
   raw=safe(root,f'controle/{bank}/registros.json').read_bytes()
   base=json.loads(raw)
   if base.get('campaign_id')!=campaign_id:raise ValueError('Campanha incorreta no banco')
   # A base permanece intacta para validar todas as ações do cadastro.
   bank_batches[bank]=(sha(raw),base,base['records'].copy(),{})
  base_hash,base,records,pages=bank_batches[bank]
  if base_hash!=expected_sha256:raise ValueError('Conflito de banco')
  return base,records,pages
 def history(before, after):
  return dict(cause=request['cause'],author=request['author'],authorization=request['authorization'],
              before=before,after=after,expected_commit=head)
 def update_catalog(bank, path, data):
  pages=catalogs(data,bank,path)
  for p, raw in pages.items():put(p,raw)
  cat_path='controle/catalogos/manifesto.json'
  cat=json.loads(changes.get(cat_path,safe(root,cat_path).read_bytes()))
  found=[item for item in cat['banks'] if item['database_id']==data['database_id']]
  if len(found)!=1:raise ValueError('Catálogo de banco ausente ou ambíguo')
  found[0].update(path=path,rows=data['row_count'],pages=sorted(pages))
  changes[cat_path]=dumps(cat)
  entry_path='configuracao/entrada-operacional.json'
  entry=json.loads(changes.get(entry_path,safe(root,entry_path).read_bytes()))
  found=[item for item in entry['control_banks'] if item['database_id']==data['database_id']]
  if len(found)!=1:raise ValueError('Entrada de banco ausente ou ambígua')
  found[0].update(path=path,rows=data['row_count'])
  changes[entry_path]=dumps(entry)
 for action in request.get('actions',[]):
  kind=action['kind']
  if kind=='config-update':
   if len(request['actions'])!=1:raise ValueError('Configuração exige pedido isolado')
   path=ENTRY;raw=safe(root,path).read_bytes()
   if sha(raw)!=action['expected_sha256']:raise ValueError('Conflito de configuração')
   entry=json_object(raw)
   if entry.get('campaign_id')!=campaign_id:raise ValueError('Campanha incorreta na configuração')
   allowed={'name':str,'identity_status':str,'repository.full_name':(str,type(None)),
            'repository.operational_branch':str,'repository.status':str,'owners.fichas':list,
            'owners.ficha.url':(str,type(None)),'owners.ficha.technical_id':(str,type(None)),
            'owners.ficha.adapter':(str,type(None)),'owners.ficha.verified':bool,
            'owners.midias.location':(str,type(None)),'owners.midias.verified':bool}
   updates=action.get('updates')
   profile_updates=action.get('profile_updates',{})
   if (not isinstance(updates,dict) or not isinstance(profile_updates,dict)
       or not (updates or profile_updates)):
    raise ValueError('Alterações ausentes')
   if profile_updates and set(profile_updates)!={'ia_project','sheet_app'}:
    raise ValueError('O vínculo da coleção exige o Projeto de IA e o App conferido')
   owners=entry.get('owners',{})
   if 'owners.fichas' in updates:
    if any(str(key).startswith('owners.ficha.') for key in updates):
     raise ValueError('Atualize apenas owners.fichas ao substituir o cadastro legado')
    validate_bindings(updates['owners.fichas'])
    if not isinstance(owners,dict):raise ValueError('owners deve ser um objeto na entrada operacional')
    owners.pop('ficha',None)
    entry['owners']=owners
   for key,value in updates.items():
    if key not in allowed or not isinstance(value,allowed[key]) or (isinstance(value,str) and not value.strip()):raise ValueError('Campo ou valor de configuração inválido: '+str(key))
    if key.startswith('owners.ficha.') and (not isinstance(owners,dict) or 'fichas' in owners
                                            or not isinstance(owners.get('ficha'),dict)):
     raise ValueError('Campos owners.ficha.* só se aplicam a uma entrada legada com ficha única')
    node=entry;parts=key.split('.')
    for part in parts[:-1]:node=node[part]
    node[parts[-1]]=value
   if 'name' in updates:
    name=entry['name']
    if any(char in name for char in '\x00\r\n'):
     raise ValueError('O nome da campanha deve ocupar uma linha')
    route=(entry.get('routes') or {}).get('configuracao') or 'configuracao/CONFIGURACAO.md'
    config_path=PurePosixPath(route).as_posix()
    safe(root,config_path)
    before=committed_file(root,head,config_path,optional=True)
    if before is not None:
     name_line=('- Nome: '+name+('' if name.endswith('.') else '.')).encode('utf-8')
     after=re.sub(rb'(?m)^- Nome:[^\r\n]*',lambda _:name_line,before,count=1)
     if after!=before:put(config_path,after)
   if 'name' in updates or profile_updates:
    profile_path='configuracao/perfil-campanha.json'
    profile_before=committed_file(root,head,profile_path,optional=True)
    if profile_updates and (profile_before is None or sha(profile_before)!=action.get('expected_profile_sha256')):
     raise ValueError('Conflito no perfil da campanha')
    if profile_before is not None:
     profile=json_object(profile_before)
     if profile.get('schema_version')!=1 or profile.get('campaign_id')!=campaign_id:
      raise ValueError('Perfil de campanha incompatível')
     if 'name' in updates:profile['name']=entry['name']
     if profile_updates:
      project=profile_updates['ia_project']
      if project is not None and (not isinstance(project,dict) or set(project)!={'provider','url'}
          or not isinstance(project['provider'],str) or not project['provider'].strip()
          or not isinstance(project['url'],str) or not project['url'].startswith('https://')):
       raise ValueError('Projeto de IA inválido')
      app=profile_updates['sheet_app']
      if (not isinstance(app,dict) or set(app)!={'id','mode','installation_id','url','scope','verified','proof'}
          or app['mode']!='conta' or app['scope']!=campaign_id or app['verified'] is not True
          or not all(isinstance(app[key],str) and app[key] for key in ('id','installation_id','url','proof'))
          or not re.fullmatch(r'(?:asdk_app_|connector_)[A-Za-z0-9_]+',app['id'])
          or not re.fullmatch(r'appgprj_[A-Za-z0-9_-]+',app['installation_id']) or not app['url'].startswith('https://')):
       raise ValueError('App de ficha geral sem identidade, prova ou escopo válido')
      profile['ia_project']=project
      profile.setdefault('integrations',{})['sheet_app']=app
     profile_after=dumps(profile)
     if profile_after!=profile_before:put(profile_path,profile_after)
   put(path,dumps(entry))
  elif kind=='method-adopt':
   if cut is not None:raise ValueError('A adoção de método exige comprovação histórica pelo Git local')
   if len(request['actions'])!=1:raise ValueError('Adoção de instrumento exige pedido isolado')
   for path,data in prepare_adoption(root,head,campaign_id,action).items():put(path,data)
  elif kind=='document':
   path=PurePosixPath(action['path']).as_posix()
   p=safe(root,path);before=p.read_bytes() if p.exists() else None
   if 'expected_sha256' not in action:raise ValueError('Pré-condição documental obrigatória')
   if path.split('/')[0] not in {'configuracao','governanca','livro','atlas','aventuras','nucleos','preparacao','historico','implantacao','controle','referencias'}:raise ValueError('Proprietário inválido')
   if path in {ENTRY,'configuracao/manifesto-instrumentos.json'}:raise ValueError('Entrada e inventário exigem procedimento específico')
   if path.endswith('/registros.json') or path.startswith(('controle/catalogos/','controle/indices/')) or any(path.startswith('controle/'+b+'/') for b in BANKS):raise ValueError('Usar operação de banco para registros; catálogos são derivados')
   if (sha(before) if before is not None else None)!=action.get('expected_sha256'):raise ValueError('Conflito documental')
   if before is not None and ('/originais/' in path or (path.startswith('historico/') and path.endswith('/original.md'))):raise ValueError('Original imutável')
   data=action['content'].encode('utf-8')
   validate_manifest_edit(path,before,data)
   put(path,data)
  elif kind=='bank':
   bank=action['bank']
   if bank not in BANKS:raise ValueError('Banco inválido')
   if bank=='identidades' and safe(root,REGISTRY_ROOT).exists():raise ValueError('Registro v2: usar identity-update/identity-create, nunca o descritor legado')
   base,records,pages=load_bank(bank,action['expected_sha256'])
   matches=[index for index,row in enumerate(base['records']) if row['ordinal']==action['ordinal']]
   if len(matches)!=1:raise ValueError('Identidade ambígua')
   index=matches[0]
   if index in pages:raise ValueError('Linha repetida no mesmo pacote')
   original=base['records'][index]
   props=action['properties']
   prior=original['properties']
   if (not isinstance(props,dict) or set(props)!=set(base['columns'])
       or any(not isinstance(value,str) for value in props.values())):
    raise ValueError('Propriedades incompletas')
   if bank=='numeracao' and props.get('Prefixo')!=prior.get('Prefixo'):
    raise ValueError('Prefixo do registro de numeração não pode ser alterado')
   if bank=='numeracao' and safe(root,REGISTRY_ROOT).exists() and any(
       props.get(k)!=prior.get(k) for k in ['Último emitido','Próximo disponível']):
    raise ValueError('Emissão exige identity-create com fila e identidades no mesmo pacote')
   if any(h.get('cause')==request['cause'] for h in original.get('operational_history',[])):
    raise ValueError('Causa já registrada: conciliar antes de repetir')
   key=base['columns'][0]
   if props[key]!=prior[key]:raise ValueError('Renomeação de identidade requer procedimento próprio')
   pp=page_path(original)
   old=safe(root,pp).read_bytes()
   if sha(old)!=action['page_expected_sha256']:raise ValueError('Conflito na página')
   body=action['page_content']
   if not isinstance(body,str) or not body.strip():raise ValueError('Página vazia')
   body=re.sub(r'<!-- estado-operacional-atual -->.*?<!-- /estado-operacional-atual -->\s*','',body,flags=re.S)
   row=copy.deepcopy(original)
   row['properties']=props.copy()
   row.setdefault('operational_history',[]).append(history(prior,row['properties']))
   row['operational_values_authority']='properties; raw_values/property_values preservam exportação histórica'
   records[index]=row
   pages[index]=(pp,body)
  elif kind=='bank-create':
   bank=action['bank']
   if bank not in {'operacoes','vinculos','pendencias'}:raise ValueError('Banco não admite criação genérica')
   base,records,pages=load_bank(bank,action['expected_sha256'])
   code=action['identity_code']
   matches=Registry(root).records(code)
   if len(matches)!=1 or matches[0]['properties'].get('Estado')!='Confirmado':raise ValueError('Identidade não comprovada ou ambígua')
   props=action['properties']
   if (not isinstance(props,dict) or set(props)!=set(base['columns'])
       or any(not isinstance(value,str) for value in props.values()) or props.get('Código')!=code):
    raise ValueError('Propriedades incompletas ou identidade divergente')
   if any(row['properties'].get('Código')==code for row in records):raise ValueError('Registro já existe; conciliar')
   pp=f'controle/{bank}/{code}.md'
   body=action['page_content']
   if safe(root,pp).exists() or not isinstance(body,str) or not body.strip():
    raise ValueError('Página existente ou vazia')
   ordinal=max((row['ordinal'] for row in records),default=0)+1
   props=props.copy()
   row=dict(ordinal=ordinal,properties=props,raw_values=None,property_values={},
            record_page=dict(source_key='git:'+pp,path=pp),operational_history=[history(None,props)])
   pages[len(records)]=(pp,body)
   records.append(row)
  elif kind=='markdown':
   session=action['session'];import_id=action['import_id']
   if not re.fullmatch(r'SES-\d{6}',session) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',import_id):raise ValueError('Identidade inválida')
   matches=Registry(root).records(session)
   if len(matches)!=1 or matches[0]['properties'].get('Estado')!='Confirmado':raise ValueError('Identidade da sessão não comprovada')
   session_path=action['session_path']
   if not session_path.startswith('historico/'+session+'/') or not safe(root,session_path).is_file():raise ValueError('SES não comprovada')
   data=base64.b64decode(action['original_base64'],validate=True);data.decode('utf-8-sig')
   folder=f'historico/{session}/transcricoes/{import_id}';path=folder+'/original.md';meta=folder+'/importacao.json'
   existing=safe(root,path)
   if existing.exists() or safe(root,meta).exists():raise ValueError('Importação existente: conciliar antes de repetir')
   put(path,data);put(meta,dumps({'campaign_id':campaign_id,'session':session,'session_path':session_path,'cause':request['cause'],'author':request['author'],'authorization':request['authorization'],'original_name':action['original_name'],'origin':action['origin'],'size_bytes':len(data),'sha256':sha(data),'text_coverage':'bytes recebidos; completude/autoria/ordem/corte/anexos dependem da conferência documental CP1','cp_status':'CP1 técnico preparado; não é aceite nem fechamento','mechanical_effect':False}))
  else:raise ValueError('Operação desconhecida')
 for bank,(_,base,records,pages) in bank_batches.items():
  path=f'controle/{bank}/registros.json'
  final=dict(base,records=records,row_count=len(records))
  put(path,dumps(final))
  for index,(pp,body) in pages.items():
   props=json.dumps(records[index]['properties'],ensure_ascii=False,indent=2)
   block=('<!-- estado-operacional-atual -->\n## Propriedades operacionais atuais\n\n'
          + '```json\n'+props+'\n```\n<!-- /estado-operacional-atual -->\n\n')
   put(pp,(block+body).encode())
  update_catalog(bank,path,final)
 if not changes:raise ValueError('Pacote vazio')
 receipt={'schema_version':'2.0','kind':'rpg.document_receipt','campaign_id':campaign_id,'cause':request['cause'],'author':request['author'],'authorization':request['authorization'],'request_sha256':fingerprint,'base_commit':request['expected_commit'],'effect_execution':False,'files':[{'path':p,'sha256':sha(b),'git_blob':git_blob(b),'size_bytes':len(b)} for p,b in sorted(changes.items())]}
 put(rp,serialize_receipt(receipt))
 return changes,None

def print_result(package,out):
 result={key:package[key] for key in ('status','already_recorded','remote_applied')}
 for key in ('recorded_commit','detail'):
  if key in package:result[key]=package[key]
 result.update(prepared=len(package['files']),output=str(out))
 print(json.dumps(result))
 return 2 if result['status']=='reconciliation_pending' else 0

def prepare_package(root,req,out):
 if out.exists():raise ValueError('Saída já existe')
 if out.is_relative_to(root):raise ValueError('Saída deve ficar fora do repositório')
 if any(a.get('kind','').startswith('identity-') for a in req.get('actions',[])):
  return print_result(write_package(root,req,out),out)
 try:
  changes,recorded_commit=_prepare(root,req)
  status=package_status(recorded_commit)
 except ReconciliationPending as exc:
  changes,status={},exc.package_status()
 out.mkdir(parents=True)
 elements=[];files=[]
 for path,data in changes.items():
  dest=safe(out,path);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
  if dest.read_bytes()!=data:raise ValueError('Releitura local divergente')
  elements.append({'path':path,'mode':'100644','type':'blob','sha':git_blob(data)})
  files.append({'path':path,'size_bytes':len(data),'sha256':sha(data),'git_blob':git_blob(data)})
 package=dict(campaign_id=campaign_for(root),expected_commit=req['expected_commit'],cause=req['cause'],
              tree_elements=elements,files=files,remote_applied=False,**status)
 (out/'pacote-git.json').write_bytes(dumps(package))
 return print_result(package,out)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True);ap.add_argument('--pedido',required=True);ap.add_argument('--saida',required=True)
 ap.add_argument('--corte-conector',help='Manifesto JSON de um corte recuperado pelo conector GitHub')
 args=ap.parse_args()
 root=Path(args.repo).resolve();out=Path(args.saida).resolve()
 req=json.loads(Path(args.pedido).read_bytes())
 with connector_cut(root,args.corte_conector,req['expected_commit']):
  return prepare_package(root,req,out)
if __name__=='__main__':sys.exit(main())
