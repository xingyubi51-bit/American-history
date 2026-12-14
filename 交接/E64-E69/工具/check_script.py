#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
口播字数统计 + 编号式写法检测
用法: python3 check_script.py 稿子/main/E04_*.txt ...
口播部分 = 从第一个【开场钩子】起,到「【核查清单】」之前的分隔线为止;
字数 = 去掉所有空白后的字符数(含标点)。
"""
import re, sys, glob

PAT = [
    (r"第[一二三四五六七八九十百]+(?![一二三四五六七八九十百]|条|款|项|篇|章|节|届|卷|修正案|次世界大战)", "第X"),  # 法条、篇名、届次、世界大战属固定词,不算
    (r"其[一二三四五六]", "其X"),
    (r"首先|其次|末了", "首先/其次"),
    (r"[两二三四五六七八九十几]个(原因|条件|问题|阶段|特点|方面|理由|办法|层面|要素|角度|维度)", "报数式"),
    (r"只有[两二三四五六七八九十]个字|一共[二三四五六七八九十]+个字|这句话.{0,4}个字", "元叙述"),
    (r"(^|\n)\s*[一二三四五六七八九十]+、", "栏目编号"),
    (r"(^|\n)【[一二三四五六七八九十]+、", "栏目编号"),
    (r"第\s*\d+\s*页", "第N页"),
    (r"[两二三四五六七八九十]+(件事|层意思|样东西|条线索|种情况|大块)|[三四五六七八九十]点[::,,]", "报数式2"),
]

def body(text):
    i = text.find("【开场钩子】")
    j = text.find("【核查清单】")
    if j != -1:
        j = text.rfind("=====", 0, j)
    return text[i:j if j != -1 else None]

def main(paths):
    for p in paths:
        t = open(p, encoding="utf-8").read()
        b = body(t)
        n = len(re.sub(r"\s", "", b))
        hits = []
        for pat, name in PAT:
            for m in re.finditer(pat, b):
                s = max(0, m.start() - 8); e = min(len(b), m.end() + 12)
                hits.append((name, b[s:e].replace("\n", " ")))
        mins = n / 270
        print(f"{p}\n  口播字数 {n}  ≈ {mins:.1f} 分钟(按 270 字/分)  编号式命中: {len(hits)}")
        for name, ctx in hits[:30]:
            print(f"    [{name}] …{ctx}…")

if __name__ == "__main__":
    ps = []
    for a in sys.argv[1:]:
        ps += glob.glob(a)
    main(sorted(ps))
