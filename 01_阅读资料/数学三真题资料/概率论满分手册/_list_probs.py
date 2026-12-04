# -*- coding: utf-8 -*-
# 列出 jsonl 中所有概率论题（按年份题号），供补题选题
import json, io, os
p = r'E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl'
used = {('moment',2021,16),('moment',2023,16),('moment',2022,8),('moment',2016,8),
        ('limit',2022,9),('limit',1989,5),('limit',2001,19),
        ('stats',2024,22),('stats',2022,22),('stats',2023,10),
        ('events',2025,16),('events',2020,7),('events',2016,7),
        ('rv',2023,22),('rv',2019,14),('rv',2018,7),('rv',2025,9),('rv',2020,14),('rv',2023,8),('rv',2024,8),
        ('joint',2016,22),('joint',2020,22),('joint',2017,22),('joint',2019,22),('joint',2022,10),('joint',2024,10),('joint',2026,8)}
for line in io.open(p, encoding='utf-8'):
    try: o = json.loads(line)
    except: continue
    kids = ' '.join(o.get('knowledge_ids') or [])
    if 'prob' not in kids and 'rand' not in kids and 'dist' not in kids:
        # 兜底：看科目/题号范围，概率题题号一般在 7-22 且含特定标签，先全打印供人工筛
        pass
    y, n = o.get('year'), o.get('number')
    stem = (o.get('stem') or '')[:60].replace('\n',' ')
    print('%s %s %s | %s | %s | %s' % (y, n, o.get('type','?'), o.get('difficulty','?'), kids[:60], stem))
