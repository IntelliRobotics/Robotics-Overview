const english=document.documentElement.lang.startsWith('en')
const toggle=document.createElement('a')
toggle.className='switch'
toggle.textContent=english?'中文':'English'
const root=new URL('../',document.currentScript.src)
toggle.href=new URL((english?'../':'en/')+location.pathname.slice(root.pathname.length),root)
document.querySelector('.md-header__inner').append(toggle)
const popup=document.createElement('dialog')
popup.className='definition'
popup.innerHTML='<button>×</button><strong></strong><p></p>'
document.body.append(popup)
popup.querySelector('button').ariaLabel=english?'Close':'关闭'
popup.onclick=e=>{if(e.target===popup||e.target.tagName==='BUTTON')popup.close()}
document.querySelectorAll('.term').forEach(b=>b.onclick=()=>{
 popup.querySelector('strong').textContent=b.textContent
 popup.querySelector('p').textContent=b.dataset.def
 popup.showModal()
})
document.querySelectorAll('.ask button').forEach(b=>b.onclick=async()=>{
 const p=b.parentElement.querySelector('p'),label=b.textContent
 try{await navigator.clipboard.writeText(p.textContent);b.textContent=english?'Copied':'已复制'}
 catch{const range=document.createRange();range.selectNodeContents(p);getSelection().removeAllRanges();getSelection().addRange(range);b.textContent=english?'Select Copy':'请手动复制'}
 b.disabled=true
 setTimeout(()=>{b.disabled=false;b.textContent=label},2500)
})
const slider=document.querySelector('.lab input')
if(slider){
 slider.oninput=()=>{
  document.querySelector('output').textContent=slider.value+'%'
  const plot=document.querySelector('#plot')
  plot.replaceChildren()
  let gap=80
  for(let i=0;i<=4;i++){
   const row=document.createElement('div'),dot=document.createElement('i')
   row.textContent=i+' · '+Number(gap.toFixed(2))
   dot.style.left=(50-gap*.26)+'%'
   row.append(dot);plot.append(row)
   gap*=1-slider.value/100
  }
 }
 slider.oninput()
}

