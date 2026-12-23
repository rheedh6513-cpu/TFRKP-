"""Static checks for the Korean Babel stages and their exported assets."""
import re,struct
from pathlib import Path
from PIL import Image
import numpy as np
from register import ROOT, STAGES

def read(file):
    return (ROOT/file).read_text(encoding="utf-8-sig")

def mesh_floats(buf,key):
    token=b'!'+bytes([len(key)])+key.encode()+b'f'
    j=buf.index(token)+len(token)
    length=struct.unpack_from('<I',buf,j)[0]
    return np.frombuffer(buf,'<f',length,j+4)

landmarks=ROOT/'gfx/models/buildings/landmarks/TFRKPHN'
gfx=read('gfx/entities/TFRKPHN_babel.gfx')
asset=read('gfx/entities/TFRKPHN_babel.asset')
buildings=read('common/buildings/TFRKPHN_babel_buildings.txt')
icons=read('interface/TFRKPHN_babel_icons.gfx')
loc=read('localisation/korean/TFRKPHN_babel_map_l_korean.yml')
logic=read('common/on_actions/TFRKPHN_babel_map_on_actions.txt')
effect=read('common/scripted_effects/TFRKPHN_babel_map_effects.txt')
decisions=read('common/decisions/TFRKPHN_ahn_babel_decisions.txt')
assert '11977;173;75;167;land;false;daejeon;' in read('map/definition.csv')
assert '11977 = { landmark_tfrkphn_hanbit = 1 }' in read('history/states/525-Chungcheong.txt')
assert read('map/buildings.txt').count('\n525;dam_spawn;')==8
assert 'owns_state = 525' in logic and 'controls_state = 525' in logic
assert 'province = 11977 instant_build = yes' in effect
for text in (gfx,asset,buildings,icons,logic,effect):
    assert text.count('{')==text.count('}')
for texture in set(re.findall('texture_\\w+ = "([^"]+)"',gfx)):
    d=(landmarks/texture).read_bytes()
    size=256 if texture.endswith('_specular.dds') else 1024
    assert d[:4]==b'DDS ' and struct.unpack_from('<II',d,12)==(size,size)
    assert len(d)==128+sum(4*(2**n)**2 for n in range(size.bit_length()))
heights=[]
for i,stage in enumerate(STAGES,1):
    k=f'tfrkphn_babel_{i}'
    assert f'set_country_flag = TFRKPHN_ahn_babel_s{i}\n' in decisions
    assert f'landmark_{k}:0 "바벨탑 {i}단계 - {stage}"' in loc
    assert f'landmark_{k} = {{' in buildings and f'building_landmark_{k}"' in asset
    assert f'pdxmesh = "{k}_mesh"' in asset and f'name = "{k}_mesh"' in gfx
    assert f'remove_building = {{ type = landmark_{k} level = 1 province = 11977' in effect
    assert f'building = landmark_{k} level > 0' in logic
    for suffix,width in [('',80),('_small',30)]:
        name=k+'_icon'+suffix
        path=f'gfx/interface/buildings/TFRKPHN/{name}.png'
        assert path in icons and 'GFX_'+name in icons
        with Image.open(ROOT/path) as image:
            assert image.size==(width*2,width)
            image.verify()
    b=(landmarks/(k+'.mesh')).read_bytes()
    assert b.startswith(b'@@b@') and (k+'Shape').encode() in b and (k+'.mesh"') in gfx
    for layer in ('diffuse','normal','specular'):
        assert f'tfrkphn_lm_atlas_{layer}.dds'.encode() in b
    p=mesh_floats(b,'p').reshape(-1,3)
    uv=mesh_floats(b,'u0').reshape(-1,2)
    assert len(p)==len(uv)<65536 and np.isfinite(p).all() and uv.min()>=0 and uv.max()<=1
    assert p[:,0].min()*.16>13.5*.26
    heights.append(p[:,1].max())
    print(stage,len(p)//3,'triangles, height',round(float(heights[-1]),2))
assert all(np.diff(heights)>0)
tests=re.findall(r'limit = \{ has_country_flag = TFRKPHN_ahn_babel_s(\d) \}.*?TFRKPHN_babel_replace_(\d) = yes',logic,re.S)
assert tests==[(str(i),str(i)) for i in range(6,0,-1)]
for done in range(7):
    expected=next((int(j) for i,j in tests if int(i)<=done),0)
    assert expected==done
print('Babel OK')
