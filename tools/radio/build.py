# [안내] 홍낙 라디오 (2026-12-16, 사용자 "홍낙 라디오는 너가 추가하고 노래 넣는 작업은 지피티한테").
# tools/radio/songs.txt 를 읽어 음악 플레이어의 방송국 파일을 만든다. 노래 파일(.ogg)은 사람이 music/TFRKPHN_radio/ 에 넣는다.
# 만드는 것: music/TFRKPHN_radio/TFRKPHN_radio.txt, TFRKPHN_radio.asset, interface/TFRKPHN_radio.gui/.gfx, localisation/korean/TFRKPHN_radio_l_korean.yml
import re,os
W='/home/claude/work/'; H=os.path.dirname(os.path.abspath(__file__))
if not os.path.isdir(W): W=os.path.normpath(os.path.join(H,'..','..'))+'/'
ST='tfrkphn_radio'
songs=[]
for ln in open(os.path.join(H,'songs.txt'),encoding='utf-8'):
    ln=ln.strip()
    if not ln or ln.startswith('#'): continue
    p=[x.strip() for x in ln.split('|')]+['','','']
    f,name,cond=p[0],p[1],p[2]
    if f.startswith('@'):   # 이미 다른 곳(music/TFRKPHN)에 정의된 곡을 빌려 온다: @곡키 | 이름(- 면 원래 이름 그대로) | 조건
        assert cond in ('','war','peace'); songs.append((None,name,cond,f[1:])); continue
    assert re.fullmatch(r'[a-z0-9_]+\.ogg',f),'파일 이름은 영문 소문자, 숫자, 밑줄만: '+f
    assert name,'이름이 비었다: '+f
    assert cond in ('','war','peace'),'조건은 war, peace, 빈칸 가운데 하나: '+cond
    for ch in '「」×·…': assert ch not in name,'게임 글꼴에 없는 글자: '+ch
    key=p[3] or 'TFRKPHN_RADIO_'+f[:-4].upper()   # 넷째 칸: 사건에서 이미 쓰는 곡 키를 그대로 쓸 때
    songs.append((f,name,cond,key))
assert songs,'곡이 하나는 있어야 한다'
assert len({s[3] for s in songs})==len(songs),'같은 파일이 두 번 있다'
miss=[s[0] for s in songs if s[0] and not os.path.exists(W+'music/TFRKPHN_radio/'+s[0])]
if miss: print('[주의] 아직 없는 노래 파일:',', '.join(miss))
T={'':'','war':'\t\tmodifier = { factor = 0 has_war = no }\n','peace':'\t\tmodifier = { factor = 0 has_war = yes }\n'}
o=['# [안내] 홍낙 라디오 곡 목록. tools/radio/build.py 가 만든다 (고치려면 tools/radio/songs.txt).\nmusic_station = "%s"\n'%ST]
for f,n,c,k in songs: o.append('\nmusic = {\n\tsong = "%s"\n\tchance = {\n\t\tfactor = 1\n\t\tmodifier = { factor = 4 tag = KOR }\n%s\t}\n}\n'%(k,T[c]))
open(W+'music/TFRKPHN_radio/TFRKPHN_radio.txt','w',encoding='utf-8',newline='\n').write(''.join(o))
open(W+'music/TFRKPHN_radio/TFRKPHN_radio.asset','w',encoding='utf-8',newline='\n').write(''.join('music = {\n\tname = "%s"\n\tfile = "%s"\n\tvolume = 0.8\n}\n'%(k,f) for f,n,c,k in songs if f))
gui=open('/tmp/kpnew/interface/TFRKP_sp_station.gui',encoding='utf-8-sig').read() if os.path.exists('/tmp/kpnew/interface/TFRKP_sp_station.gui') else None
tpl=os.path.join(H,'station_gui.tpl')
if gui: open(tpl,'w',encoding='utf-8',newline='\n').write(gui.replace('\r\n','\n'))   # 본편 슈퍼이벤트 방송국 틀을 한 번 떠 둔다
gui=open(tpl,encoding='utf-8').read()
gui=gui.replace('tfrkp_superevents_faceplate',ST+'_faceplate').replace('tfrkp_superevents_stations_entry',ST+'_stations_entry').replace('GFX_radio_tfrkp_superevents_stations_album_art','GFX_'+ST+'_album_art')
# 본편 슈퍼이벤트 방송국은 고를 수 없게 그림 버튼에 alwaystransparent 를 걸어 두었다. 홍낙 라디오는 골라야 하니 뺀다.
i=gui.index(ST+'_stations_entry'); gui=gui[:i]+gui[i:].replace('\t\t\talwaystransparent = yes\n','').replace('clicksound = decisions_ui_button','clicksound = click_close')
open(W+'interface/TFRKPHN_radio.gui','w',encoding='utf-8',newline='\n').write('# [안내] 홍낙 라디오 화면 (본편 TFRKP_sp_station.gui 와 같은 꼴). tools/radio/build.py 가 만든다.\n'+gui)
open(W+'interface/TFRKPHN_radio.gfx','w',encoding='utf-8',newline='\n').write('# [안내] 홍낙 라디오 표지. tools/radio/build.py 가 만든다.\nspriteTypes = {\n\tspriteType = {\n\t\tname = "GFX_%s_album_art"\n\t\ttexturefile = "gfx/interface/TFRKPHN_radio_album_art.png"\n\t\tnoOfFrames = 2\n\t}\n}\n'%ST)
L=['﻿l_korean:\n # [안내] 홍낙 라디오 이름과 곡 이름. tools/radio/build.py 가 만든다.\n %s_TITLE:0 "홍낙 라디오"\n'%ST]
for f,n,c,k in songs:
    if n!='-': L.append(' %s:0 "%s"\n'%(k,n.replace('"','\\"')))
open(W+'localisation/korean/TFRKPHN_radio_l_korean.yml','w',encoding='utf-8',newline='\n').write(''.join(L))
print('곡',len(songs))
