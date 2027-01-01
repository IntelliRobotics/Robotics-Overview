(() => {
  'use strict';
  const en = document.querySelector('.book-head')?.dataset.edition === 'en';
  const t = (a, b) => en ? b : a;
  const num = (n, digits = 2) => String(Number(n.toFixed(digits)));
  const signed = n => (n > 0 ? '+' : '') + num(n);
  const meter = (text, width, color) =>
    '<div class="gauge"><span>'+text+'</span><div><i style="width:'+Math.min(Math.max(width,0),100)+'%;background:'+color+'"></i></div></div>';
  const colors = ['#295ee7', '#149d88'];
  const chart = (a, x, b, y) => meter(a,x,colors[0]) + meter(b,y,colors[1]);
  function graph(values, limit, max, label, line) {
    const points = values.map((v,i) => (16+i*408/(values.length-1))+','+(116-v/max*92));
    const y = 116-limit/max*92;
    return '<svg role="img" aria-label="'+label+'" class="graph" viewBox="0 0 440 134">'+
      '<path d="M16 10V116H426" fill="none" stroke="#cbd8ed"/>'+
      '<path d="M16 '+y+'H426" stroke="#139a7b" stroke-width="1.8" stroke-dasharray="5 4"/>'+
      '<text x="423" y="'+(y-7)+'" text-anchor="end" font-size="12" fill="#097b68">'+line+'</text>'+
      '<polyline points="'+points.join(' ')+'" fill="none" stroke="#2866fb" stroke-linejoin="round" stroke-width="2.5"/>'+
      points.map((p,i)=>'<circle cx="'+p.split(',')[0]+'" cy="'+p.split(',')[1]+'" r="4" stroke="white" stroke-width="1.5" fill="#265bea"/><text x="'+p.split(',')[0]+'" y="131" text-anchor="middle" font-size="10" fill="#516077">'+(i+(values.length===10?1:0))+'</text>').join('')+'</svg>';
  }
  function road(x) {
    return '<div class="road" aria-hidden="true"><div class="road-target"><b>100 cm</b></div>'+
      '<div class="little-bot" style="left:'+((x-80)*2.5)+'%"><i></i><i></i></div></div>'+
      '<div class="road-ticks"><span>80 cm</span><span>90</span><span>100</span><span>110</span><span>120 cm</span></div>';
  }
  const demos = {
    stop: {
      knobs:[[t('车头位置','Front edge'),80,120,1,94,'cm']],
      run(x) {
        const d = 100-x, ok = Math.abs(d)<=2;
        const desc=d>0?t('还差 ','Short by ')+d+' cm':d<0?t('超出 ','Past by ')+(-d)+' cm':t('刚好在线上','Right on the line');
        return [road(x),desc, ok?t('达标','On target'):t('未达标','Outside target'), '100 − '+x+' = '+num(d)+' cm'];
      }
    },
    wheel: {
      knobs:[[t('转动圈数','Turns'),0,10,0.5,5,''],[t('打滑损失','Travel lost'),0,60,5,10,'%']],
      run(n,s) {
        const x=n*20, y=x*(1-s/100);
        return [chart(t('按车轮推算','From wheels'),x/2,t('实际前进','Actual'),y/2), x+' cm',num(y)+' cm',
          n+' × 20 × (1 − '+s+'%) = '+num(y)+' cm'];
      }
    },
    delay: {
      knobs:[[t('运动速度','Speed'),-2,2,.25,2,'m/s'],[t('画面延迟','Image delay'),0,150,10,50,'ms']],
      run(v,d) {
        const e=3-v*d/10;
        return ['<div class="bias-scale"><span style="left:'+(50+e/70*100)+'%"></span></div><div class="road-ticks"><span>−35 cm</span><span>0</span><span>+35 cm</span></div>',
          t('位置偏差','Position error'),signed(e)+' cm',
          '3 cm − ('+v+' m/s × '+num(d/1000,3)+' s × 100 cm/m) = '+num(e)+' cm'];
      }
    },
    feedback: {
      knobs:[[t('每步走剩余距离的','Fraction per step'),10,200,10,50,'%']],
      run(k) {
        const v=[0];
        for(let i=0;i<6;i++) v.push(v[i]+(100-v[i])*k/100);
        return [graph(v,100,205,t('从第零步到第六步的位置','Position from step zero to six')+' '+v.map(x=>num(x)).join(', '),'100 cm'),
          t('第六步位置','At step six'),num(v[6],3)+' cm',
          t('逐步位置（厘米）','Position by step (cm)')+'  '+v.map(x=>num(x,3)).join(' → ')];
      }
    },
    cycle: {
      knobs:[[t('每次用时','Time per try'),2,10,.5,5,'s'],[t('成功率','Success rate'),0,100,5,90,'%']],
      run(s,p) {
        const n=Math.floor(60/s), e=n*p/100;
        return [chart(t('可尝试次数','Full attempts'),n/30*100,t('期望得分','Expected points'),e/30*100),t('期望得分','Expected points'),num(e),
          t('60 秒内能试 ','Attempts in 60 s · ')+n+t(' 次。',' · ')+n+' × '+p+'% = '+num(e)];
      }
    },
    beam: {
      knobs:[[t('伸出长度','Overhang'),5,20,1,10,'cm']],
      run(l) {
        const r=l/10, b=r*r*r, x=34+18*l, y=26+b*8;
        const svg='<svg viewBox="0 0 440 122" class="graph" aria-hidden="true"><path d="M33 10v92m0-76H414" stroke="#a6b6ce" stroke-dasharray="5 4"/><path d="M34 26 Q'+(34+12*l)+' 26 '+x+' '+y+'" fill="none" stroke="#2763ea" stroke-width="7" stroke-linecap="round"/><path d="M26 10V98" stroke="#344860" stroke-width="11"/><path d="M'+x+' '+y+'v21m-6-6 6 6 6-6" fill="none" stroke="#de7a10" stroke-width="3"/></svg>';
        return [svg,t('下弯量（示意图放大）','Sag (exaggerated)'),num(b,3)+' mm','1 mm × ('+l+' / 10)³ = '+num(b,3)+' mm'];
      }
    },
    gear: {
      knobs:[[t('减速比','Reduction ratio'),1,10,1,5,': 1']],
      run(n) {
        return [chart(t('转速','Speed'),100/n,t('转矩','Torque'),n*10),num(600/n)+' rpm',num(.18*n)+' N·m',
          t('每分钟圈数','Turns per minute')+' = 600 / '+n+'<br>'+t('转矩','Torque')+' = 0.2 × '+n+' × 0.9'];
      }
    },
    power: {
      knobs:[[t('总电流','Current'),0,200,10,60,'A']],
      run(a) {
        const v=12.6-a*.015, h=a*a*.015;
        return [chart(t('端电压','Voltage'),v/12.6*100,t('内部发热','Heating'),h/6),v.toFixed(2)+' V',num(h)+' W',
          '12.6 − '+a+' × 0.015 = '+v.toFixed(2)+' V<br>'+a+'² × 0.015 = '+num(h)+' W'];
      }
    },
    drift: {
      knobs:[[t('经过时间','Time'),0,180,5,120,'s'],[t('每秒读取次数','Readings per second'),10,100,10,10,'Hz']],
      run(s,hz) {
        const d=s*.5;
        return [meter(t('累计误差','Accumulated error'),d/90*100,colors[0]),t('累计角度误差','Angular error'),num(d)+'°',
          (s*hz)+t(' 次',' readings')+' × (0.5° / '+hz+') = '+num(d)+'°'];
      }
    },
    clock: {
      knobs:[[t('最后一轮用时','Final round'),2,24,1,14,'ms']],
      run(x) {
        const v=[...Array(9).fill(4),x];
        return [graph(v,10,24,t('每一轮用时','Time per round')+' '+v.join(', '),'10 ms'),
          t('平均 ','Mean ')+num((36+x)/10)+' ms',x>10?t('超时 1 次','1 late'):t('都准时','All on time'),'(9 × 4 + '+x+') / 10 = '+num((36+x)/10)+' ms'];
      }
    }
  };
  document.querySelectorAll('[data-lab]').forEach(el=>{
    const demo=demos[el.dataset.lab], root=el.querySelector('.workbench');
    // Only the lab directory pairs a prompt with a live experiment. Lesson
    // questions stay independent of any changes to the embedded sliders.
    const prompt=el.closest('.lab-chapter')?.querySelector('.prompt');
    const modes=prompt?.querySelector('[data-question]');
    const body=prompt?.querySelector('.prompt-body');
    const practice=body?.textContent;
    let current='', mode='current';
    function showQuestion() {
      if(!modes) return;
      const question=mode==='current'?current:practice;
      if(body.textContent===question) return;
      body.textContent=question;
      prompt.querySelector('[data-fallback]').hidden=true;
      const copy=prompt.querySelector('[data-copy]');
      copy.classList.remove('copied');
      copy.querySelector('span').textContent=t('复制提问','Copy prompt');
    }
    if(modes) {
      modes.hidden=false;
      modes.querySelectorAll('button').forEach(button=>{
        button.addEventListener('click',()=>{
          mode=button.dataset.mode;
          modes.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
          showQuestion();
        });
      });
    }
    const canvas=document.createElement('div'), controls=document.createElement('div'), output=document.createElement('div');
    canvas.className='instrument'; output.className='readings'; output.setAttribute('role','status');
    root.append(canvas,controls,output);
    const sliders=demo.knobs.map(([text,min,max,step,val,unit])=>{
      const label=document.createElement('label');
      label.innerHTML='<span>'+text+'</span><b></b><input type="range" step="'+step+'" min="'+min+'" max="'+max+'" value="'+val+'">';
      const input=label.querySelector('input');
      controls.append(label);
      input.addEventListener('input',render);
      return {input,val,unit,label};
    });
    function render() {
      const values=sliders.map(({input,label,unit})=>{
        const str=input.value+' '+unit;
        label.querySelector('b').textContent=str;
        input.setAttribute('aria-valuetext',str);
        return input.valueAsNumber;
      });
      const [view,a,b,formula]=demo.run(...values);
      canvas.innerHTML=view;
      output.innerHTML='<div><b>'+a+'</b><strong>'+b+'</strong></div><span>'+formula+'</span>';
      if (modes) {
        const fields={x:values[0],y:values[1],a,b};
        current=modes.dataset.question.replace(/@([xyab])\b/g,(_,key)=>fields[key]);
        showQuestion();
      }
    }
    el.querySelector('[data-reset]').addEventListener('click',()=>{
      sliders.forEach(({input,val})=>input.value=val);
      render();
    });
    render();
  });
})();
