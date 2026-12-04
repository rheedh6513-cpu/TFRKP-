# 위원회에 오는 북한 장군 다섯 초상화 (사용자가 보낸 초록 배경 사진). tools/hmp/photos/src_<줄기>.png -> gfx/leaders/KOR/TFRKPHN_rokg_<키>.png
import os, subprocess, sys
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
import importlib.util as _iuf; _spf = _iuf.spec_from_file_location('portrait_frame', R + 'tools/portrait_frame.py'); _pf = _iuf.module_from_spec(_spf); _spf.loader.exec_module(_pf)	# 본편 비율 (tools/portrait_frame.py)
subprocess.run([sys.executable, R + 'tools/hmp/style.py'], check=True, stdout=subprocess.DEVNULL)
M = {'pak_jong_chon': 'pjc', 'ri_yong_gil': 'ryg', 'rim_kwang_il': 'rki', 'ri_thae_sop': 'rts', 'kang_sun_nam': 'ksn'}
for k, ph in M.items():
    im = Image.open(R + f'tools/hmp/photos/{ph}.png').convert('RGB'); W, H = im.size
    if W / H > 156 / 210: nw = int(H * 156 / 210); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: nh = int(W * 210 / 156); im = im.crop((0, int(H * 0.04), W, int(H * 0.04) + nh))
    (_pf.frame(Image.open(R + f'tools/hmp/photos/{ph}.png')) or im.resize((156, 210), Image.LANCZOS)).save(R + f'gfx/leaders/KOR/TFRKPHN_rokg_{k}.png')
print('ok')
