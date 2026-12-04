# -*- coding: utf-8 -*-
import io
s = io.open(r'E:/考研/数学/01_阅读资料/数学三真题资料/概率论满分手册/mobile/index.html', encoding='utf-8').read()
checks = {
    'underbrace总纲': '\\underbrace',
    '逐个读记号': '逐个读这串记号',
    '二项泊松机制': '每次试验最多贡献',
    '分位数': '分位数',
    '枢轴量': '枢轴量',
    '指示变量': '指示变量',
    '简单随机样本': '简单随机样本',
    '矩估计': '矩估计',
    '公式法三步': '公式法三步',
    '分布函数法三步': '分布函数法三步',
    '机制版边界': '抛物线',
    '角色钉死': '角色钉死',
}
for k, m in checks.items():
    print(k, '|', s.count(m))
