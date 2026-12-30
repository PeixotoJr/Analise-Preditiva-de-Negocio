// Funções comuns a todos os laboratórios
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const br=(v,d=0)=>Number(v).toLocaleString('pt-BR',{minimumFractionDigits:d,maximumFractionDigits:d}).replace('-','−');
const reais=(v,d=0)=>(v<0?'−':'')+'R$ '+br(Math.abs(v),d);
const esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
// Sorteio com semente fixa: todos os alunos veem os mesmos números
const semente=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const normal=r=>Math.sqrt(-2*Math.log(1-r()))*Math.cos(2*Math.PI*r());
// Rascunhos ficam só neste navegador; se ele não permitir, o laboratório funciona sem guardar
const guarda={ler:k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},gravar:(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
// Exercício de classificar: itens [texto, resposta, explicação]; opções na ordem dos botões
function classificar(alvo,opcoes,itens){
  const el=$(alvo),r=Array(itens.length).fill(null);
  el.innerHTML=itens.map((t,i)=>`<div class="item"><p id="${el.id}t${i}"><b>${i+1}.</b> ${t[0]}</p><div class="botoes" role="group" aria-labelledby="${el.id}t${i}">${opcoes.map((o,j)=>`<button aria-pressed="false" data-i="${i}" data-j="${j}">${o}</button>`).join('')}</div><div class="resp" role="status"></div></div>`).join('')+'<p class="placar" role="status"></p>';
  el.onclick=e=>{const b=e.target.closest('button');if(!b)return;const i=+b.dataset.i,j=+b.dataset.j,certo=opcoes[j]===itens[i][1];
    if(r[i]===null)r[i]=certo;
    b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
    b.closest('.item').querySelector('.resp').innerHTML=certo?`<b class="ok">Certo.</b> ${itens[i][2]}`:'<b class="nao">Ainda não.</b> Tente outra opção.';
    const f=r.filter(x=>x!==null).length;el.querySelector('.placar').textContent=`Certas na primeira tentativa: ${r.filter(Boolean).length} de ${f} respondidas.`};
}
// ---- Contas ----
const soma=v=>v.reduce((a,b)=>a+b,0),media=v=>soma(v)/v.length,desvio=v=>{const m=media(v);return Math.sqrt(media(v.map(k=>(k-m)**2)))};
const correl=(a,b)=>{const p=media(a),q=media(b);return soma(a.map((k,i)=>(k-p)*(b[i]-q)))/Math.sqrt(soma(a.map(k=>(k-p)**2))*soma(b.map(k=>(k-q)**2)))};
// Mínimos quadrados: X é uma lista de colunas; freio > 0 dá a regressão Ridge (use colunas padronizadas)
function regressao(X,y,freio=0){
  const mx=X.map(media),my=media(y),k=X.length,A=X.map((a,i)=>[...X.map((b,j)=>soma(a.map((v,t)=>(v-mx[i])*(b[t]-mx[j])))+(i===j?freio:0)),soma(a.map((v,t)=>(v-mx[i])*(y[t]-my)))]);
  for(let i=0;i<k;i++){let p=i;for(let r=i+1;r<k;r++)if(Math.abs(A[r][i])>Math.abs(A[p][i]))p=r;[A[i],A[p]]=[A[p],A[i]];for(let r=0;r<k;r++)if(r!==i){const f=A[r][i]/A[i][i];for(let c=i;c<=k;c++)A[r][c]-=f*A[i][c]}}
  const b=A.map((l,i)=>l[k]/l[i]),b0=my-soma(b.map((v,i)=>v*mx[i])),prever=Z=>(Z[0]||y).map((_,t)=>b0+soma(b.map((v,i)=>v*Z[i][t])));
  const e=prever(X).map((p,t)=>y[t]-p);return{b0,b,prever,r2:1-soma(e.map(v=>v*v))/soma(y.map(v=>(v-my)**2)),res:e};
}
const erros=(real,prev)=>{const e=real.map((v,i)=>v-prev[i]);return{mae:media(e.map(Math.abs)),rmse:Math.sqrt(media(e.map(v=>v*v))),mape:100*media(e.map((v,i)=>Math.abs(v/real[i])))}};
const dif=(v,k=1)=>v.slice(k).map((x,i)=>x-v[i]);
function acf(v,K){const m=media(v),d=v.map(x=>x-m),t=soma(d.map(x=>x*x));return Array.from({length:K},(_,k)=>soma(d.slice(k+1).map((x,i)=>x*d[i]))/t)}
function pacf(v,K){const r=acf(v,K);let f=[r[0]],s=[r[0]];for(let k=1;k<K;k++){const a=(r[k]-soma(f.map((x,j)=>x*r[k-1-j])))/(1-soma(f.map((x,j)=>x*r[j])));f=[...f.map((x,j)=>x-a*f[k-1-j]),a];s.push(a)}return s}
// ---- Gráficos em SVG: a função devolve {x:[min,max],y:[min,max],xl,yl,xt,yt,h,corpo(X,Y,W,H)} e é redesenhada quando a largura muda ----
const marcas=(a,b,n=5)=>{const p=10**Math.floor(Math.log10((b-a)/n)),q=(b-a)/n/p,s=p*(q<1.5?1:q<3.5?2:q<7.5?5:10),r=[];for(let v=Math.ceil(a/s-1e-9)*s;v<=b+s*1e-6;v+=s)r.push(+v.toFixed(8));return r};
const num=v=>br(v,Math.abs(v)%1>1e-9?(Math.abs(v)*10%1>1e-6?2:1):0);
function grafico(sel,f){
  const g=$(sel);const desenha=()=>{const c=f(),W=Math.max(120,g.clientWidth||320),H=c.h||260,E=c.e??50,D=12,T=c.yl?24:10,B=c.xl?42:24;g.setAttribute('height',H);
    const X=v=>E+(W-E-D)*(v-c.x[0])/(c.x[1]-c.x[0]),Y=v=>T+(H-T-B)*(1-(v-c.y[0])/(c.y[1]-c.y[0])),xt=c.xt||marcas(...c.x,W<420?4:6).map(v=>[v,num(v)]);
    let h=(c.yt||marcas(...c.y)).map(v=>`<line x1="${E}" x2="${W-D}" y1="${Y(v)}" y2="${Y(v)}" stroke="#cfd9f0"/><text x="${E-6}" y="${Y(v)+4}" text-anchor="end">${num(v)}</text>`).join('');
    h+=xt.filter((_,i)=>xt.length<=(W-E)/42||i%Math.ceil(xt.length*42/(W-E))===0).map(([v,t])=>`<text x="${X(v)}" y="${H-B+17}" text-anchor="middle">${t}</text>`).join('');
    if(c.xl)h+=`<text x="${(E+W-D)/2}" y="${H-4}" text-anchor="middle">${c.xl}</text>`;if(c.yl)h+=`<text x="2" y="12">${c.yl}</text>`;
    g.innerHTML=h+c.corpo(X,Y,W,H);g.escala={E,D,T,B,W,H,c}};
  const o=new ResizeObserver(desenha);o.observe(g.parentNode);desenha();return desenha;
}
const linha=(X,Y,p,cor,l=2.5,tr='')=>`<polyline fill="none" stroke="var(--${cor})" stroke-width="${l}" ${tr?`stroke-dasharray="${tr}"`:''} points="${p.map(([a,b])=>X(a).toFixed(1)+','+Y(b).toFixed(1)).join(' ')}"/>`;
const pontos=(X,Y,p,cor,r=4)=>p.map(([a,b])=>`<circle cx="${X(a).toFixed(1)}" cy="${Y(b).toFixed(1)}" r="${r}" fill="var(--${cor})" fill-opacity=".75"/>`).join('');
const rotulo=(x,y,t,cor='tinta',a='start')=>`<text x="${x}" y="${y}" text-anchor="${a}" style="fill:var(--${cor});font-weight:700">${t}</text>`;
// Barras de autocorrelação, com a faixa do acaso
const barrasCor=(sel,f,titulo)=>grafico(sel,()=>{const{v,n}=f(),k=2/Math.sqrt(n);return{x:[0,v.length+1],y:[-1,1],h:210,e:38,yt:[-1,-.5,0,.5,1],yl:titulo,xl:'Atraso',xt:v.map((_,i)=>[i+1,i+1]).filter(([i])=>v.length<9||i===1||i%(v.length>18?6:4)===0),
  corpo:(X,Y)=>`<rect x="${X(0)}" width="${X(v.length+1)-X(0)}" y="${Y(k)}" height="${Y(-k)-Y(k)}" fill="var(--ceu)" fill-opacity=".35"/>`+v.map((b,i)=>`<line x1="${X(i+1)}" x2="${X(i+1)}" y1="${Y(0)}" y2="${Y(b)}" stroke="var(--${Math.abs(b)>k?'azul':'ceu'})" stroke-width="${v.length>18?5:9}"/>`).join('')+`<line x1="${X(0)}" x2="${X(v.length+1)}" y1="${Y(0)}" y2="${Y(0)}" stroke="var(--tinta)"/>`}});
const liga=(ids,f)=>{ids.split(' ').forEach(i=>$('#'+i).addEventListener('input',f));f()},val=i=>+$('#'+i).value;
const MES=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'],mesAno=i=>MES[i%12]+'/'+(21+Math.floor(i/12));
// Quadros que rolam para o lado também precisam rolar pelo teclado
addEventListener('DOMContentLoaded',()=>$$('.scroll').forEach(e=>{if(e.tagName!=='NAV')e.tabIndex=0}));
