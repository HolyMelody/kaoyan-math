# -*- coding: utf-8 -*-
import json, os

J = r"E:\考研\数学\01_阅读资料\数学三真题资料\阅读版\数学三真题按题号整理.jsonl"
want = [(2025,21),(2024,6),(2022,15),(2022,21)]
with open(J, encoding="utf-8") as f:
    for line in f:
        q = json.loads(line)
        if (q["year"], q["number"]) in want and q.get("subject")=="线性代数":
            print("="*100)
            print(q["year"], q["number"], q["section"])
            print("--- STEM ---")
            print(q["stem"])
            print("--- OPTIONS ---")
            print(q.get("options"))
            print("--- ANSWER ---")
            print(q["answer"])
            print("--- SOLUTION ---")
            print(q["solution"])
