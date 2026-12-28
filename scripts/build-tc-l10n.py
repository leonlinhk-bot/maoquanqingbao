#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成「繁體」对照表并写进独立页（tools.html / agent.html）。

背景：docs.html 的文案来自 data/docs.json（自带 sc/tc 两版），所以能跟着
localStorage.hkii_lang 切换；tools.html / agent.html 是硬编码简体文案，
没有繁体版本 → 主页选了「繁體」后进这两页仍是简体。

做法：用 opencc(s2hk) 在**构建时**把页面里出现过的中文串转成繁体，落成
window.TC_MAP（整串精确匹配，保词组正确）+ window.TC_CHAR（单字兜底，
给「1964 条」这类动态拼接串用）。页面运行时按 hkii_lang 决定是否套用。

改完这两个页面的文案后重跑本脚本即可；不要手改 TC_MAP 区块。
"""
import json
import re
import sys
import opencc

ROOT = "/Users/leonliang/maoquanqingbao/"
PAGES = ["tools.html", "agent.html"]
START = "<!-- tc-l10n:start -->"
END = "<!-- tc-l10n:end -->"

cc = opencc.OpenCC("s2hk")
HAN = re.compile(r"[\u4e00-\u9fff]")

RUNTIME = r"""
<script>
/* 繁體模式：按 localStorage.hkii_lang（与 docs.html 同一口径）把简中文本换成繁体。
   映射表由 scripts/build-tc-l10n.py 用 opencc s2hk 生成，勿手改。 */
(function(){
  var L = "sc";
  try{ L = localStorage.getItem("hkii_lang") || "sc"; }catch(e){}
  document.documentElement.lang = L === "tc" ? "zh-Hant" : "zh-Hans";
  if(L !== "tc") return;
  var M = window.TC_MAP || {}, CH = window.TC_CHAR || {};
  function byChar(s){
    return s.replace(/[\u4e00-\u9fff]/g, function(c){ return CH[c] || c; });
  }
  function cv(s){
    if(!s) return s;
    var k = String(s).trim();
    if(!k) return s;
    var v = M[k];
    if(v != null) return String(s).replace(k, v);
    return byChar(String(s));
  }
  function walk(root){
    if(!root || root.nodeType !== 1) return;
    var it = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n, list = [];
    while((n = it.nextNode())){
      var p = n.parentNode && n.parentNode.nodeName;
      if(p === "SCRIPT" || p === "STYLE") continue;
      if(!HAN_RE.test(n.nodeValue || "")) continue;
      list.push(n);
    }
    list.forEach(function(t){ var x = cv(t.nodeValue); if(x !== t.nodeValue) t.nodeValue = x; });
    if(root.querySelectorAll){
      root.querySelectorAll("[placeholder],[title],[aria-label],[alt]").forEach(function(el){
        ["placeholder","title","aria-label","alt"].forEach(function(a){
          var v = el.getAttribute(a);
          if(!v) return;
          var x = cv(v);
          if(x !== v) el.setAttribute(a, x);
        });
      });
    }
  }
  var HAN_RE = /[\u4e00-\u9fff]/;
  if(document.title) document.title = cv(document.title);
  walk(document.body);
  // 动态回填（feed 条数等）之后再转一次
  new MutationObserver(function(ms){
    ms.forEach(function(m){
      if(m.type === "childList"){
        m.addedNodes.forEach(function(nd){
          if(nd.nodeType === 1) walk(nd);
          else if(nd.nodeType === 3){
            if(HAN_RE.test(nd.nodeValue || "")){
              var x = cv(nd.nodeValue);
              if(x !== nd.nodeValue) nd.nodeValue = x;
            }
          }
        });
      } else if(m.type === "characterData"){
        if(HAN_RE.test(m.target.nodeValue || "")){
          var x = cv(m.target.nodeValue);
          if(x !== m.target.nodeValue) m.target.nodeValue = x;
        }
      }
    });
  }).observe(document.body, {childList:true, subtree:true, characterData:true});
})();
</script>
"""


def collect(html: str):
    """收集要转换的中文串：文本节点、title、属性、脚本字符串字面量。"""
    no_js = re.sub(r"<script[^>]*>.*?</script>", "", html, flags=re.S)
    no_js = re.sub(r"<style[^>]*>.*?</style>", "", no_js, flags=re.S)
    text = re.sub(r"<[^>]+>", "\n", no_js)
    cands = set()
    for line in text.split("\n"):
        k = line.strip()
        if k and HAN.search(k):
            cands.add(k)
    for m in re.finditer(r"<title>(.*?)</title>", html, flags=re.S):
        k = m.group(1).strip()
        if HAN.search(k):
            cands.add(k)
    for m in re.finditer(r'(?:placeholder|title|aria-label|alt)="([^"]+)"', html):
        k = m.group(1).strip()
        if HAN.search(k):
            cands.add(k)
    # 脚本里的中文字面量（' 已复制 ' 这类动态文案）
    scripts = "".join(re.findall(r"<script[^>]*>(.*?)</script>", html, flags=re.S))
    for m in re.finditer(r"'([^'\n]{0,80}[\u4e00-\u9fff][^'\n]{0,80})'|\"([^\"\n]{0,80}[\u4e00-\u9fff][^\"\n]{0,80})\"", scripts):
        k = (m.group(1) or m.group(2)).strip()
        if k and HAN.search(k):
            cands.add(k)
    return cands


def build_map(cands):
    m = {}
    for k in cands:
        tc = cc.convert(k)
        if tc != k:
            m[k] = tc
    return m


def build_char_map(html: str):
    chars = set(HAN.findall(re.sub(r"<script[^>]*>.*?</script>", "", html, flags=re.S)))
    cm = {}
    for c in chars:
        t = cc.convert(c)
        if t != c:
            cm[c] = t
    return cm


def main():
    changed = []
    for name in PAGES:
        p = ROOT + name
        html = open(p, encoding="utf-8").read()
        # 去掉旧区块再生成（幂等）
        html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", html, flags=re.S)
        m = build_map(collect(html))
        cm = build_char_map(html)
        block = (
            START
            + "\n"
            + "<script>\nwindow.TC_MAP = "
            + json.dumps(m, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            + ";\nwindow.TC_CHAR = "
            + json.dumps(cm, ensure_ascii=False, sort_keys=True)
            + ";\n</script>"
            + RUNTIME
            + END
            + "\n"
        )
        assert "</body>" in html
        html = html.replace("</body>", block + "</body>", 1)
        open(p, "w", encoding="utf-8").write(html)
        changed.append((name, len(m), len(cm)))
    for name, n, c in changed:
        print(f"{name}: TC_MAP {n} 条, TC_CHAR {c} 字")


if __name__ == "__main__":
    sys.exit(main())
