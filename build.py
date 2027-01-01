from pathlib import Path
import shutil, subprocess, sys, json
from html import escape
base='https://intellirobotics.github.io/Robotics-Overview/'
rows=[line.split('|') for line in Path('lessons.txt').read_text(encoding='utf8').splitlines()]
assert len(rows)==24 and all(len(r)==9 for r in rows)
for en in (False,True):
 def tr(zh,eng):return eng if en else zh
 lang=tr('zh','en')
 docs=Path('docs-'+lang)
 docs.mkdir(exist_ok=True)
 shutil.copytree('assets',docs/'assets',dirs_exist_ok=True)
 lessons=rows[int(en)::2]
 home=tr('学习地图','Learning map')
 name=tr('机器人入门','Robotics Overview')
 nav=[{home:'index.md'}]
 cards=''
 for i,(key,title,field,term,meaning,intro,example,q,a) in enumerate(lessons):
  assert key==chr(65+i) and '{'+term+'}' in intro
  n=f'{i+1:02}'
  slug=key.lower()
  nav.append({n+' · '+field:slug+'.md'})
  cards+=f'<a href="{slug}/"><b>{n} <span>↗</span></b><strong>{title}</strong><small>{field}</small></a>'
  intro=intro.replace('{'+term+'}',f'<button class="term" aria-haspopup="dialog" data-def="{meaning}">{term}</button>')
  prompt=tr(f'我刚开始学习机器人。请用小车送水的例子，先用日常语言解释“{term}”，再和我一起分析这个问题：{q} 每次只问我一个引导问题，等我回答再往下讲。遇到新词先解释，最后换一个场景考我。',f'I am new to robotics. Explain {term} in everyday language using a cart carrying water. Help me reason through this question: {q} Ask one guiding question at a time and wait for my reply. Define new words first. Finish with a different scenario.')
  lab=''
  if key=='H':
   lab=f"""<div class="lab"><label>{tr('每轮走剩余距离的百分之几？','How much of the gap per turn?')} <output>50%</output><input type="range" min="25" max="200" step="25" value="50"></label><div id="plot"></div><small>{tr('虚线是终点。负数表示越过终点，单位为厘米。','The dashed line is the goal. Negative gaps mean overshoot. Values in cm.')}</small></div>"""
  nextlink=tr('回到学习地图','Back to map') if i==11 else lessons[i+1][1]
  href='index.md' if i==11 else chr(98+i)+'.md'
  (docs/(slug+'.md')).write_text(f"""<div class="meta">{n} / 12　 ·　 {field}</div>

# {title}

{intro}

## {tr('跟着算一算' if key in 'CDEFGHIJL' else '试试看','Work through an example')}

{example}

{lab}

## {tr('先猜，再看答案','Make a prediction')}

{q}

<details><summary>{tr('展开思路','Show reasoning')}</summary><p>{a}</p></details>

<div class="ask"><button>{tr('复制提问','Copy prompt')}</button><strong>{tr('问问 AI','Ask AI')}</strong><p>{prompt}</p></div>

<a class="next" href="{href}">{nextlink} →</a>
""",encoding='utf8')
 (docs/'index.md').write_text(f"""---
hide:
  - navigation
  - toc
  - title
---

<section class="hero"><div><div class="meta">ROBOTICS　 /　 01 — 12</div><h1>{tr('让小车送一杯水','Deliver a cup of water')}</h1><p>{tr('怎样让它绕开椅子，停在线边，还不洒水？从这个小任务出发，认识机器人的 12 个系统。无需编程基础。','Can a cart avoid a chair, stop at a line and keep the water in the cup? Explore 12 robot systems. No coding experience needed.')}</p><a class="start" href="a/">{tr('从第一课开始','Start lesson one')}　→</a></div><img src="assets/cart.svg" alt="{tr('双轮小车载着一杯水驶向终点','A wheeled cart carrying water toward the finish')}"></section>

<div class="maphead"><h2>{home}</h2><span>{tr('点击','Select a ')}<button class="term" data-def="{tr('机器人能接收周围的信息，按规则决定下一步，再通过动作影响周围的世界。','A robot can sense its surroundings, choose actions using rules and act on the world.')}">{tr('机器人','robot')}</button>{tr('这样的下划线词查看解释',' or another underlined term for a definition')}</span></div>
<div class="cards">{cards}</div>

## {tr('把 12 课连起来','Connect the lessons')}

{tr('想象小车没能停住。先沿五条线排查，每条线都从一个能观察到的现象开始。','Imagine the cart missed its stop. Trace five questions back to the lessons.')}

{tr('- 能量从哪来？看 [电池](e.md) 在起步时能否供电。\n- 力怎么传？看 [齿轮](d.md) 能否带动 [车轮](c.md)。\n- 消息可靠吗？核对 [读数](f.md)、[位置](g.md) 和 [时间](j.md)。\n- 谁决定动作？核对 [路线](i.md)、[纠偏](h.md) 和 [控制权](k.md)。\n- 怎样证明修好了？按 [任务条件](a.md) 检查 [托盘](b.md)，再做 [独立测试](l.md)。','- Energy — Can the [battery](e.md) supply startup power?\n- Force — Can the [gears](d.md) drive the [wheels](c.md)?\n- Information — Check [readings](f.md), [position](g.md) and [time](j.md).\n- Decisions — Review the [route](i.md), [corrections](h.md) and [authority](k.md).\n- Evidence — Check the [tray](b.md) against the [task](a.md) and [test again](l.md).')}
""",encoding='utf8')
 conf=Path(lang+'.toml')
 conf.write_text(f"""[project]
site_name = "{name}"
site_url = "{base+tr('','en/')}"
docs_dir = "{docs}"
site_dir = "{tr('site','site/en')}"
extra_css = ["assets/style.css"]
extra_javascript = ["assets/app.js"]
nav = {json.dumps(nav,ensure_ascii=False).replace('": ', '" = ')}
[project.theme]
language = "{lang}"
logo = "assets/logo.svg"
favicon = "assets/logo.svg"
font = false
""",encoding='utf8')
 subprocess.run([sys.executable,'-m','zensical','build','-f',str(conf),'--clean'],check=True)


