# Gera as versões de cada LP para o seu subdomínio (um repositório por página).
# uso: python3 deploy.py <pasta_saida>
import os,shutil,sys
SRC=os.path.dirname(os.path.abspath(__file__));OUT=sys.argv[1]
M={'auxilio-acidente':'auxilio-acidente','bpc-infantil':'bpcinfantil','bpc-loas':'bpcloas','bpc-deficiencia':'bpcdeficiencia','bpc-idoso':'bpcidoso'}
for folder,sub in M.items():
  dom=f'{sub}.motaadvocacia.com';o=f'{OUT}/lp-{sub}'
  if os.path.exists(o):
    for f in os.listdir(o):
      if f!='.git': (shutil.rmtree if os.path.isdir(f'{o}/{f}') else os.remove)(f'{o}/{f}')
  else: os.makedirs(o)
  for f in os.listdir(f'{SRC}/{folder}'): shutil.copy(f'{SRC}/{folder}/{f}',o)
  os.makedirs(f'{o}/assets',exist_ok=True)
  for f in ['aline.jpg','ariadne.jpg','favicon.png']: shutil.copy(f'{SRC}/assets/{f}',f'{o}/assets/{f}')
  s=open(f'{o}/index.html').read().replace('../assets/','assets/').replace(f'https://luizafurtado15.github.io/mota-lps/{folder}/',f'https://{dom}/')
  assert 'luizafurtado15.github.io' not in s and '../' not in s
  open(f'{o}/index.html','w').write(s)
  open(f'{o}/CNAME','w').write(dom+'\n')
  open(f'{o}/README.md','w').write(f'# {dom}\n\nLanding page Mota Advogados Associados, gerada de luizafurtado15/mota-lps/{folder} por deploy.py. Editar no mota-lps e republicar.\n')
  print(dom)
