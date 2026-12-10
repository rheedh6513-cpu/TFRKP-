# -*- coding: utf-8 -*-
# 임종석 대통령 인물 (사용자 2026-12-10 15시 7분 제미나이 초상화). 원본 인물 KOR_im_jong_seok_char 대신 이 모드 인물로 대통령을 세운다.
#  초상화: tools/portrait_green.py 로 gfx/leaders/KOR/TFRKPHN_ijs.png (다른 대통령과 같은 구도로 자름, 제미나이 별 로고 덮음).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
DESC = ('§Y판문점의 준비위원장§!\\n\\n임종석은 김부겸 정부에서 국무총리를 지낸 사람입니다.\\n\\n'
        '1966년 전라남도 장흥에서 태어났습니다. 한양대학교에 다니던 1989년 전국대학생대표자협의회 의장을 맡았고, 서울 성동에서 국회의원을 두 번 지냈습니다. '
        '서울시 정무부시장을 거쳐 문재인 정부의 첫 대통령 비서실장을 맡았고, 2018년 남북정상회담 준비위원장으로 판문점 회담을 준비했습니다. '
        '물러난 뒤에는 남북경제문화협력재단 이사장으로 돌아가 북방으로 가는 길부터 열자고 말했습니다.\\n\\n'
        '전쟁이 끝나고 북쪽이 군정 아래 놓였을 때, 그는 군복을 거두고 그 자리를 공무원과 선거관리위원으로 채우겠다고 약속하며 대통령이 되었습니다.')
def build():
    wr('common/characters/TFRKPHN_n2_ijs_characters.txt', '# [안내] tools/nx_trees/ijs.py 가 만든다.\ncharacters = {\n\tKOR_TFRKPHN_ijs_char = {\n\t\tname = KOR_TFRKPHN_ijs_char\n'
       '\t\tportraits = { civilian = { large = GFX_portrait_TFRKPHN_ijs } }\n\t\tcountry_leader = {\n\t\t\tdesc = TFRKPHN_ijs_desc\n\t\t\ttraits = { TFRKPHN_trait_leader_ijs }\n'
       '\t\t\tideology = centrist\n\t\t\texpire = "2065.1.1"\n\t\t\tid = -1\n\t\t}\n\t}\n}\n')
    wr('common/country_leader/TFRKPHN_n2_ijs_traits.txt', '# [안내] tools/nx_trees/ijs.py 가 만든다.\nleader_traits = {\n\tTFRKPHN_trait_leader_ijs = {\n\t\trandom = no\n'
       '\t\tstability_factor = 0.02\n\t\tpolitical_power_factor = 0.05\n\t\tai_will_do = { factor = 1 }\n\t}\n}\n')
    wr('interface/TFRKPHN_n2_ijs.gfx', 'spriteTypes = {\n\tspriteType = { name = "GFX_portrait_TFRKPHN_ijs" texturefile = "gfx/leaders/KOR/TFRKPHN_ijs.png" }\n}\n')
    wr('localisation/korean/TFRKPHN_n2_ijs_l_korean.yml', 'l_korean:\n # [안내] tools/nx_trees/ijs.py 가 만든다.\n KOR_TFRKPHN_ijs_char:0 "임종석"\n'
       ' TFRKPHN_trait_leader_ijs:0 "판문점의 준비위원장"\n' + f' TFRKPHN_ijs_desc:0 "{DESC}"\n', bom=True)
    fp = R + 'events/TFRKPHN_nx_events.txt'
    s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    a1 = 'if = { limit = { NOT = { has_character = KOR_im_jong_seok_char } } recruit_character = KOR_im_jong_seok_char }'
    a2 = 'KOR_im_jong_seok_char = { add_country_leader_role = { country_leader = { ideology = centrist expire = "2065.1.1" } promote_leader = yes } }'
    if a1 in s:
        s = s.replace(a1, 'if = { limit = { NOT = { has_character = KOR_TFRKPHN_ijs_char } } recruit_character = KOR_TFRKPHN_ijs_char }\t# nx_ijs')
        s = s.replace(a2, 'KOR_TFRKPHN_ijs_char = { promote_character = yes }')
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
if __name__ == '__main__':
    build(); print('ok')
