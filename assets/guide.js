(() => {
  'use strict';
  const one = (sel, root = document) => root.querySelector(sel);
  const all = (sel, root = document) => [...root.querySelectorAll(sel)];
  const head = one('.book-head');
  if (!head) return;
  const en = head.dataset.edition === 'en';
  const t = (zh, english) => en ? english : zh;
  const root = new URL(head.dataset.root, location.href);
  const link = path => new URL(path, root).href;
  const terms = window.robotTerms;
  const clean = s => s.normalize('NFKC').trim().toLowerCase();
  const node = (tag, text, cls) => {
    const el = document.createElement(tag);
    el.textContent = text;
    if(cls) el.className = cls;
    return el;
  };
  const language = one('#language');
  const syncHash = () => { language.hash = location.hash; };
  syncHash();
  addEventListener('hashchange',syncHash);
  const enableTableScroll=()=>{
    for(const table of all('article table')) {
      if (table.scrollWidth > table.clientWidth + 1) {
        table.tabIndex=0;
        table.setAttribute('aria-label',t('数据表，可横向滚动','Data table, scroll horizontally'));
      } else {
        table.removeAttribute('tabindex');
        table.removeAttribute('aria-label');
      }
    }
  };
  enableTableScroll();
  addEventListener('resize',enableTableScroll);
  addEventListener('load',enableTableScroll);
  document.addEventListener('toggle',enableTableScroll,true);
  one('.hamburger').addEventListener('keydown',e => {
    if (['Enter',' '].includes(e.key)) {
      e.preventDefault();
      one('#__drawer').click();
    }
  });
  const rail = one('.reading-bar');
  if (rail) {
    const setProgress = () => {
      const length = Math.max(1,document.documentElement.scrollHeight-innerHeight);
      rail.style.transform = 'scaleX('+Math.min(1,Math.max(0,scrollY/length))+')';
    };
    addEventListener('scroll',setProgress,{passive:true});
    addEventListener('resize',setProgress);
    setProgress();
  }
  // Read state stays on this device. The same lesson keys work in both editions.
  const shelf = 'robotics-overview.2027.read';
  let read = new Set();
  try {
    const saved = JSON.parse(localStorage.getItem(shelf) || '[]');
    if (Array.isArray(saved)) read=new Set(saved.filter(k=>/^0[1-7]$/.test(k)));
  } catch {}
  const mark = one('[data-mark]');
  const refreshRead = () => {
    if (mark) {
      const done = read.has(mark.dataset.mark);
      mark.setAttribute('aria-pressed',String(done));
      one('span',mark).textContent=done?t('已读 · 撤销','Read · Undo'):t('标记为已读','Mark as read');
    }
    if (!one('[data-start]')) return;
    one('[data-finished]').textContent = read.size;
    const entries=all('[data-lesson]');
    entries.forEach(a=>{
      const done=read.has(a.dataset.lesson);
      a.classList.toggle('finished',done);
      if (done) {
        one('span',a).textContent='✓';
        a.setAttribute('aria-label',t('已读','Read')+' '+a.dataset.lesson+' '+one('h3',a).textContent);
      }
    });
    if (read.size>0 && read.size<7) {
      const upcoming=entries.find(a=>!read.has(a.dataset.lesson));
      const start=one('[data-start]');
      start.href=upcoming.href;
      one('span',start).textContent = t('继续第 '+Number(upcoming.dataset.lesson)+' 课','Resume lesson '+Number(upcoming.dataset.lesson));
    }
  };
  mark?.addEventListener('click',()=>{
    const k=mark.dataset.mark;
    if(read.has(k)) read.delete(k); else read.add(k);
    try { localStorage.setItem(shelf,JSON.stringify([...read])); } catch {}
    refreshRead();
  });
  refreshRead();

  // Never send text to a service. Only an explicit click writes to the clipboard.
  const notice = one('.copy-toast');
  let toastTimer;
  const toast = text => {
    clearTimeout(toastTimer);
    notice.textContent=text;
    notice.classList.add('show');
    toastTimer=setTimeout(()=>notice.classList.remove('show'),2300);
  };
  async function copy(text, btn, fallback) {
    const label=one('span',btn);
    const original=t('复制提问',btn.hasAttribute('data-copy-term')?'Copy question':'Copy prompt');
    let success=false;
    try {
      await navigator.clipboard.writeText(text);
      success=true;
    } catch {
      const field=document.createElement('textarea');
      field.value=text;
      field.readOnly=true;
      field.className='scratch';
      (btn.closest('dialog') || document.body).append(field);
      field.select();
      try { success=document.execCommand('copy'); } catch {}
      field.remove();
      btn.focus({preventScroll:true});
    }
    if (!success) {fallback();return}
    label.textContent=t('已复制','Copied');
    btn.classList.add('copied');
    toast(t('已复制，可以粘贴到 AI 对话里了','Copied. Paste it into your AI chat.'));
    setTimeout(()=>{label.textContent=original;btn.classList.remove('copied')},2300);
  }
  all('[data-copy]').forEach(btn=>btn.addEventListener('click',()=>{
    const box=btn.closest('.prompt'),body=one('.prompt-body',box);
    copy(body.textContent.trim(),btn,()=>{
      one('[data-fallback]',box).hidden=false;
      const r=new Range();r.selectNodeContents(body);
      getSelection().removeAllRanges();getSelection().addRange(r);
    });
  }));
  const termBox=one('#term-box'), finder=one('#finder');
  for(const modal of [termBox,finder]) {
    one('[data-close]',modal).addEventListener('click',()=>modal.close());
    modal.addEventListener('click',e=>{
      if(e.target!==modal) return;
      const b=modal.getBoundingClientRect();
      if(e.clientX<b.left || e.clientX>b.right || e.clientY<b.top || e.clientY>b.bottom) modal.close();
    });
  }
  const termCopy=one('[data-copy-term]');
  const openTerm = key => {
    const data=terms[key];
    if (!data) return;
    one('#term-name').textContent=data.name;
    one('#term-alt').textContent=data.alt;
    one('#term-alt').lang=en?'zh':'en';
    one('#term-meaning').textContent=data.meaning;
    one('#term-example').textContent=data.example;
    const go=one('#term-more');
    go.href=link(data.link);
    go.onclick=()=>termBox.close();
    const manual=one('[data-manual]');
    manual.replaceChildren(); manual.hidden=true;
    const prompt=t('我第一次学机器人。请用生活中的例子解释“'+data.name+'”（'+data.alt+'）。书里的例子是“'+data.example+'”请换一个例子，再问我一道小题，等我答完再解释。新词先用白话讲清。','I am new to robotics. Explain “'+data.name+'” in everyday language. The guide gives this example. “'+data.example+'” Give me a different example, then ask one question. Wait for my answer and define new words before using them.');
    one('span',termCopy).textContent=t('复制提问','Copy question');
    termCopy.onclick=()=>copy(prompt,termCopy,()=>{
      const text=node('textarea',prompt);
      text.readOnly=true;manual.hidden=false;
      manual.replaceChildren(node('small',t('长按或按 Ctrl / ⌘ + C 复制','Long-press or use Ctrl / ⌘ + C')),text);
      text.select();
    });
    termBox.showModal();
    termBox.scrollTop=0;
  };
  all('a[data-term]').forEach(a=>a.addEventListener('click',e=>{
    if(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || !terms[a.dataset.term]) return;
    e.preventDefault();openTerm(a.dataset.term);
  }));
  const filter=one('#term-filter');
  if(filter) {
    const category=one('#category');
    const entries=all('.definition').map(el=>[el,clean(el.innerText)]);
    const apply=()=>{
      let count=0;
      const q=clean(filter.value), s=category.value;
      for(const [el,text] of entries) {
        el.hidden=(s && el.dataset.group!==s) || !text.includes(q);
        if(!el.hidden) count++;
      }
      one('#nothing').hidden=count>0;
      one('#counter').textContent=count+t(' 个概念',count===1?' term':' terms');
    };
    filter.addEventListener('input',apply);
    category.addEventListener('change',apply);
    addEventListener('hashchange',()=>{
      if(terms[location.hash.slice(1)]) {
        filter.value='';category.value='';apply();
        document.getElementById(location.hash.slice(1))?.scrollIntoView();
      }
    });
  }

  // Rank literal matches so even a single Chinese character can be searched.
  const field=one('input',finder), status=one('#finder-status'), results=one('#results');
  let index=[], loaded=false, failed=false;
  function search() {
    const q=clean(field.value);
    results.replaceChildren();
    if(!q) {
      status.textContent=t('常用入口','Quick links');
      for(const a of all('.routes a').slice(1)) {
        const r=node('a',a.textContent);
        r.href=a.href;results.append(r);
      }
      return;
    }
    const found=[];
    for(const [id,term] of Object.entries(terms)) {
      const title=clean(term.name+' '+term.alt);
      const order=[term.name,term.alt].map(clean).includes(q)?130:title.includes(q)?96:clean(term.meaning+' '+term.example).includes(q)?24:0;
      if(order) found.push({order,title:term.name+' · '+term.alt,summary:term.meaning,url:'glossary/#'+id,type:t('概念','Term')});
    }
    for(const [url,title,body,heading] of index) {
      const where=clean(body).indexOf(q);
      const score=clean(heading).includes(q)?100:!heading && clean(title).includes(q)?105:where>=0?50:0;
      if(!score) continue;
      const summary=where>34?'…'+body.slice(where-30):body;
      found.push({order:score,title:heading?title+' · '+heading:title,summary,url,type:t('阅读','Read')});
    }
    const uniq=new Set();
    const best=found.sort((a,b)=>b.order-a.order).filter(r=>{
      if(uniq.has(r.url)) return false;
      uniq.add(r.url);return true;
    });
    status.textContent=best.length?t('匹配 '+best.length+' 项'+(best.length>24?'，显示前 24 项':''),best.length+' matches'+(best.length>24?', showing the first 24':'')):t('没找到，试试“电机”或“位置”','No match. Try “motor” or “position”.');
    if(!loaded) status.textContent+=failed?t(' · 暂时只能查词典',' · Glossary only, index unavailable'):t(' · 正在载入全文',' · Loading articles');
    for(const {url,title,summary,type} of best.slice(0,24)) {
      const r=node('a','');
      r.href=link(url);
      r.append(node('small',type),node('strong',title),node('p',summary.slice(0,150)));
      results.append(r);
    }
    one('.finder-body').scrollTop=0;
  }
  const openSearch=async()=>{
    if(termBox.open || finder.open) return;
    field.value='';finder.showModal();search();field.focus();
    if(!loaded) {
      try {
        const res=await fetch(link('atlas/search.json'));
        if(!res.ok) throw Error();
        index=await res.json(); loaded=true;
      } catch { failed=true; }
      search();
    }
  };
  one('.finder-open').addEventListener('click',openSearch);
  field.addEventListener('input',search);
  finder.addEventListener('click',e=>{
    const a=e.target.closest('a');
    if(!a) return;
    finder.close();
    if(a.href===location.href) revealSection();
    if(filter){filter.value='';one('#category').value='';filter.dispatchEvent(new Event('input'))}
  });
  finder.addEventListener('keydown',e=>{
    if(e.isComposing) return;
    const matches=all('a',results);
    if(!matches.length) return;
    const idx=matches.indexOf(document.activeElement);
    if(e.key==='Enter' && document.activeElement===field) {e.preventDefault(); matches[0].click()}
    if(e.key==='ArrowDown' || e.key==='ArrowUp') {
      e.preventDefault();
      const next=idx+(e.key==='ArrowDown'?1:-1);
      (matches[next] || field).focus();
    }
  });
  document.addEventListener('keydown',e=>{
    if(e.defaultPrevented || e.isComposing || e.target.closest('input,textarea,select,[contenteditable]')) return;
    if((e.key==='/' && !e.ctrlKey && !e.metaKey) || ((e.ctrlKey||e.metaKey) && e.key.toLowerCase()==='k')) {
      e.preventDefault();openSearch();
    }
  },true);

  const setView=id=>{
    all('[data-panel]').forEach(panel=>panel.hidden=panel.dataset.panel!==id);
    all('[data-view]').forEach(btn=>btn.setAttribute('aria-pressed',String(btn.dataset.view===id)));
  };
  function revealSection() {
    const panel=location.hash.match(/^#view-([1-5])$/);
    if (panel) setView(panel[1]);
    const target=panel ? one('#view-'+panel[1]) : location.hash==='#further' ? one('details#further') : null;
    if (!target) return;
    if (target.tagName==='DETAILS') target.open=true;
    target.scrollIntoView({block:'start'});
  }
  if(one('[data-view]')) {
    setView('1');
    all('[data-view]').forEach(btn=>btn.addEventListener('click',()=>{
      setView(btn.dataset.view);
      history.replaceState(null,'','#view-'+btn.dataset.view);
      syncHash();
    }));
  }
  if(one('[data-view], details#further')) {
    revealSection();
    addEventListener('hashchange',revealSection);
  }
  if (one('.lab-index')) {
    const links=all('.lab-index a');
    const labs=all('[data-lab]');
    function scrollSpy() {
      const i=Math.max(0,labs.findLastIndex(el=>el.getBoundingClientRect().top<innerHeight*.4));
      links.forEach((a,n)=>n===i?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));
    }
    addEventListener('scroll',scrollSpy,{passive:true});scrollSpy();
  }
})();
