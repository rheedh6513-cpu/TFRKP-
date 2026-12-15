# [안내] 국회 색 (2026-12-15 사용자 "빨강으로 그럼해", "헌정회복연대를 헌정파랑으로").
# 삼김 내각제 국회 화면(TFRKPHN_parl)은 원래대로: 신민당 빨강, 헌정회복연대 남색(헌정파랑).
# 본편 국회 화면도 같게: 신민당이 생기면 1번 칸 막대를 민주당 파랑 대신 빨강으로, 헌정회복연대가 생기면 2번 칸 막대를 국민의힘 빨강 대신 헌정파랑으로.
#   새 막대 GFX_TFRKPHN_SND_Bar, GFX_TFRKPHN_HJR_Bar 를 같은 값(KOR_DP_right, KOR_PPP_display)으로 그리고, 깃발에 따라 원래 막대와 바꿔 보인다.
import re
W='/home/claude/work/'
GFX='''# [안내] 본편 국회 반원의 신민당(빨강), 헌정회복연대(헌정파랑) 막대. tools/snd_color/build.py 가 만든다.
spriteTypes = {
	progressbartype = {
		name = GFX_TFRKPHN_SND_Bar
		textureFile1 = "gfx/interface/GUI/national_assembly/DP.dds"
		textureFile2 = "gfx/interface/GUI/national_assembly/empty.dds"
		color = { 0.878 0.212 0.165 0 }
		colortwo = { 0 0 0 0 }
		size = { x = 350 y = 350 }
		effectFile = "gfx/FX/progress_radial_legco.shader"
		steps = 100000
	}
	progressbartype = {
		name = GFX_TFRKPHN_HJR_Bar
		textureFile1 = "gfx/interface/GUI/national_assembly/PPP.dds"
		textureFile2 = "gfx/interface/GUI/national_assembly/empty.dds"
		color = { 0.129 0.106 0.490 0 }
		colortwo = { 0 0 0 0 }
		size = { x = 350 y = 350 }
		effectFile = "gfx/FX/progress_radial_legco.shader"
		steps = 100000
	}
}
'''
open(W+'interface/TFRKPHN_natasm_color.gfx','w',encoding='utf-8',newline='\n').write(GFX)
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
def gui(s):
    if 'NatAsm_SND_bar' in s: return s
    nl='\r\n' if '\r\n' in s else '\n'
    def add_after(s,name,new,sprite):
        m=re.search(r'\t\t\ticonType = \{\s*\n\s*name = "'+name+r'".*?\n\t\t\t\}',s,re.S)
        blk=m.group(0); nb=blk.replace('"'+name+'"','"'+new+'"').replace(re.search(r'quadTextureSprite = "[^"]+"',blk).group(0),'quadTextureSprite = "'+sprite+'"')
        nb=re.sub(r'\s*pdx_tooltip = [^\n]*','',nb)
        return s[:m.end()]+nl+nb.replace('iconType = {','iconType = {\t# TFRKPHN 국회 색 (tools/snd_color)',1)+s[m.end():]
    s=add_after(s,'NatAsm_PPP_bar','NatAsm_HJR_bar','GFX_TFRKPHN_HJR_Bar')
    s=add_after(s,'NatAsm_DP_bar','NatAsm_SND_bar','GFX_TFRKPHN_SND_Bar')
    return s
edit(W+'interface/TFRKP/TFR_Korea_NatAsm.gui',gui)
def sg(s):
    if 'NatAsm_SND_bar' in s: return s
    nl='\r\n' if '\r\n' in s else '\n'
    a='\t\t\tNatAsm_DIS_bar = {'
    assert s.count(a)==1
    s=s.replace(a,'\t\t\tNatAsm_SND_bar = { frame = KOR_DP_right }\t# TFRKPHN 국회 색 (tools/snd_color)'+nl+'\t\t\tNatAsm_HJR_bar = { frame = KOR_PPP_display }'+nl+a,1)
    b='\t\t\tNatAsm_DIS_bar_visible = {'
    assert s.count(b)==1
    s=s.replace(b,'\t\t\tNatAsm_DP_bar_visible = { NOT = { has_country_flag = TFRKPHN_snd_formed } }\t# TFRKPHN 국회 색 (tools/snd_color)'+nl+
        '\t\t\tNatAsm_SND_bar_visible = { has_country_flag = TFRKPHN_snd_formed }'+nl+
        '\t\t\tNatAsm_PPP_bar_visible = { NOT = { has_country_flag = TFRKPHN_hjr_formed } }'+nl+
        '\t\t\tNatAsm_HJR_bar_visible = { has_country_flag = TFRKPHN_hjr_formed }'+nl+b,1)
    return s
edit(W+'common/scripted_guis/TFR_scripted_guis_NatAsm.txt',sg)
print('ok')
