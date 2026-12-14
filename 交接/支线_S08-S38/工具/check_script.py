#!/usr/bin/env python3
"""口播字数与编号式写法检查。用法: python3 check_script.py 稿子文件.txt [...]
口播部分 = 头部信息块之后,到【核查清单】分隔线之前。字数 = 去掉所有空白后的字符数(含标点)。"""
import re, sys

BAD = [
    r"第[一二三四五六七八九十0-9]+[,，、点个步类种笔页条件]", r"其[一二三四五六七八九十]", r"首先", r"其次", r"(?<=[。\n])最后[,，]", r"再次",
    r"[两二三四五六七八九十]+个(原因|条件|阶段|问题|层面|方面|理由|变量|配方|要素)",
    r"[两二三四五六七八九十]+(种|样|件)(事|东西|办法|原因|回答)(?=[:，,：])",
    r"只有[一二三四五六七八九十]+个字", r"一共[一二三四五六七八九十]+个字",
]
def main(paths):
    for p in paths:
        t = open(p, encoding="utf-8").read()
        lines = t.split("\n")
        # 口播起点:第二条 ===== 之后;终点:包含【核查清单】的上一条 =====
        eq = [i for i, l in enumerate(lines) if l.startswith("=====")]
        start = eq[1] + 1 if len(eq) > 1 else 0
        end = len(lines)
        for i, l in enumerate(lines):
            if "【核查清单】" in l:
                end = i - 1 if i > 0 and lines[i-1].startswith("=====") else i
                break
        body = "\n".join(lines[start:end])
        n = len(re.sub(r"\s", "", body))
        cjk = len(re.findall(r"[\u4e00-\u9fff]", body))
        theater = sum(len(re.sub(r"\s", "", m)) for m in re.findall(r"【小剧场[^】]*】(.*?)(?=\n【|\Z)", body, flags=re.S))
        print(f"{p}\n  口播字数(含标点,不含空白): {n}   纯汉字: {cjk}   小剧场: {theater} ({theater/max(n,1):.1%})")
        hits = 0
        for pat in BAD:
            for m in re.finditer(pat, body):
                s = max(0, m.start()-12); print("  ! 编号式:", body[s:m.end()+12].replace("\n", " ")); hits += 1
        print(f"  编号式命中: {hits}")
main(sys.argv[1:])
