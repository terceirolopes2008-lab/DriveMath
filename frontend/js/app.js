const $ = s => document.querySelector(s);
const charts = {};
let lastSimulation = null;
function setTheme(theme){document.body.dataset.theme=theme;const light=theme==='light';$('#theme-toggle').setAttribute('aria-label',light?'Ativar tema escuro':'Ativar tema claro');$('.theme-label').textContent=light?'Tema escuro':'Tema claro';$('.theme-icon').textContent=light?'◐':'☼';}
setTheme(localStorage.getItem('drivemath-theme')||'dark');
$('#theme-toggle').addEventListener('click',()=>{const next=document.body.dataset.theme==='dark'?'light':'dark';setTheme(next);localStorage.setItem('drivemath-theme',next);});

function showModule(name){$('#home-screen').hidden=true;$('#laboratorio').classList.add('is-open');document.querySelectorAll('.nav').forEach(x=>x.classList.toggle('active',x.dataset.view===name));document.querySelectorAll('.view').forEach(x=>x.classList.toggle('active',x.id==='view-'+name));window.scrollTo({top:0,behavior:'smooth'});if(name==='sim')$('#run-sim').click();if(name==='functions')$('#run-fn').click();}
function showHome(){ $('#laboratorio').classList.remove('is-open');$('#home-screen').hidden=false;window.scrollTo({top:0,behavior:'smooth'});}
document.querySelectorAll('.nav').forEach(btn=>btn.addEventListener('click',()=>showModule(btn.dataset.view)));
document.querySelectorAll('.content-card').forEach(btn=>btn.addEventListener('click',()=>showModule(btn.dataset.open)));
$('#back-home').addEventListener('click',showHome);$('#brand-home').addEventListener('click',e=>{e.preventDefault();showHome();});

function toast(message) { const el = $('#toast'); el.textContent = message; el.classList.add('show'); setTimeout(() => el.classList.remove('show'), 4200); }
async function post(path, body) {
  const response = await fetch('/api/' + path, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)});
  const data = await response.json(); if (!response.ok) throw new Error(data.error || 'Erro ao calcular.'); return data;
}
function num(id) { return Number($(id).value); }
function metric(label, value, unit) { return `<div class="metric"><span>${label}</span><b>${value}</b><em>${unit || ''}</em></div>`; }
function resultCard(title, headline, steps, extra='') {
  return `<article class="card result-card"><h3>${title}</h3><div class="math-result">${headline}</div>${extra}<ul class="steps">${steps.map(s=>`<li>${s}</li>`).join('')}</ul></article>`;
}
function draw(id, label, points, key, color, labelX='tempo (s)') {
  if (charts[id]) charts[id].destroy();
  charts[id] = new Chart($('#'+id), {type:'line',data:{datasets:[{label, data:points.map(p=>({x:p.t ?? p.x,y:p[key]})),borderColor:color,backgroundColor:color+'25',borderWidth:2,pointRadius:0,fill:true,tension:0.18}]},options:{responsive:true,maintainAspectRatio:false,parsing:false,plugins:{legend:{labels:{color:'#a9bac8',font:{family:'DM Mono',size:10}}}},scales:{x:{type:'linear',title:{display:true,text:labelX,color:'#8293a2'},ticks:{color:'#75899a'},grid:{color:'#1c2a35'}},y:{ticks:{color:'#75899a'},grid:{color:'#1c2a35'}}}}});
}
function animate(points, duration) {
  const car = $('#vehicle'), state = $('#sim-state'); state.textContent='SIMULANDO';
  const values = points.map(p=>p.position), min=Math.min(...values), max=Math.max(...values), span=max-min||1;
  let i=0; const step=()=>{const p=points[i]; car.style.left=`${4+88*(p.position-min)/span}%`; i++; if(i<points.length){setTimeout(step,Math.max(25,Math.min(80,duration*1000/points.length)));}else state.textContent='CONCLUÍDO';}; step();
}

$('#run-sim').addEventListener('click', async () => {
  try {
    const data=await post('simulation',{s0:num('#s0'),v0:num('#v0'),a:num('#acc'),duration:num('#duration')}); lastSimulation=data;
    $('#sim-metrics').innerHTML=metric('Posição final',data.finalPosition.toFixed(2),'m')+metric('Velocidade final',data.finalVelocity.toFixed(2),`m/s · ${(data.finalVelocityKmh).toFixed(1)} km/h`)+metric('Deslocamento',data.displacement.toFixed(2),'m')+metric('Distância percorrida',data.distance.toFixed(2),'m');
    draw('chart-position','posição (m)',data.points,'position','#36d9f5'); draw('chart-velocity','velocidade (m/s)',data.points,'velocity','#4be0a4'); draw('chart-acceleration','aceleração (m/s²)',data.points,'acceleration','#ffbc62');
    $('#sim-explanation').innerHTML=`<h3>Como interpretar</h3><p>${data.explanation}</p><p><code>${data.equations.join(' &nbsp;·&nbsp; ')}</code></p>${data.turnTime!==null?`<p>Inversão de sentido em t = ${data.turnTime.toFixed(3)} s.</p>`:''}`; animate(data.points,data.duration);
  } catch(e) { toast(e.message); }
});

$('#run-fn').addEventListener('click', async()=>{try{const d=await post('functions',{kind:$('#fn-kind').value,a:num('#fn-a'),b:num('#fn-b'),c:num('#fn-c'),xmin:num('#fn-min'),xmax:num('#fn-max')});$('#fn-result').innerHTML=resultCard(`${d.type} · ${d.expression}`,`Domínio: ${d.domain}`,[],`<p>Imagem no intervalo analisado: ${d.range}</p><div class="steps">${d.table.map(p=>`<li>x = ${p.x} → f(x) = ${p.y}</li>`).join('')}</div>`);if(charts.fn)charts.fn.destroy();charts.fn=new Chart($('#chart-function'),{type:'line',data:{datasets:[{label:d.expression,data:d.points,borderColor:'#36d9f5',pointRadius:2}]},options:{parsing:false,plugins:{legend:{labels:{color:'#a9bac8'}}},scales:{x:{type:'linear',ticks:{color:'#8293a2'},grid:{color:'#1c2a35'}},y:{ticks:{color:'#8293a2'},grid:{color:'#1c2a35'}}}}});}catch(e){toast(e.message);}});
$('#run-limit').addEventListener('click',async()=>{try{const d=await post('limits',{expression:$('#lim-expr').value,variable:$('#lim-var').value,point:$('#lim-point').value,direction:$('#lim-dir').value});$('#lim-result').innerHTML=resultCard(`limite de ${d.expression} quando ${d.point}`,d.result,d.steps,`<p>${d.interpretation}</p>`);}catch(e){toast(e.message);}});
$('#run-der').addEventListener('click',async()=>{try{const d=await post('derivatives',{expression:$('#der-expr').value,variable:$('#der-var').value,second:$('#der-second').checked});$('#der-result').innerHTML=resultCard(`f(x) = ${d.original}`,`f′(x) = ${d.first}${d.second?` &nbsp; | &nbsp; f″(x) = ${d.second}`:''}`,d.steps,`<p>${d.interpretation}</p>`);}catch(e){toast(e.message);}});
$('#run-int').addEventListener('click',async()=>{try{const d=await post('integrals',{expression:$('#int-expr').value,variable:$('#int-var').value,definite:$('#int-def').checked,lower:num('#int-low'),upper:num('#int-high')});$('#int-result').innerHTML=resultCard(`Integral de ${d.expression}`,d.definite?`Resultado = ${d.result}`:`${d.result} + C`,d.steps,`<p>${d.interpretation}</p>`);}catch(e){toast(e.message);}});

function vectorFrom(id){return $(id).value.split(',').map(x=>x.trim()===''?NaN:Number(x.trim()));}
function fmt(value){return Number(value).toLocaleString('pt-BR',{maximumFractionDigits:3});}
function vectorText(v){return `(${v.map(fmt).join('; ')})`;}
function answerTile(label,value,formula=''){return `<article class="answer-tile"><span>${label}</span><strong>${value}</strong>${formula?`<small>${formula}</small>`:''}</article>`;}
$('#run-vectors').addEventListener('click',async()=>{try{const d=await post('vectors',{a:vectorFrom('#vec-a'),b:vectorFrom('#vec-b'),scalarA:num('#vec-k')});const pieces=[answerTile('A + B',vectorText(d.addition)),answerTile('A − B',vectorText(d.subtraction)),answerTile('A · B',fmt(d.dot),'produto escalar'),answerTile('|A|',fmt(d.normA),'módulo de A'),answerTile('|B|',fmt(d.normB),'módulo de B'),answerTile('k · A',vectorText(d.scalarMultiplication),`k = ${fmt(d.scalarA)}`),answerTile('Ângulo entre A e B',d.angleDegrees===null?'indefinido':`${fmt(d.angleDegrees)}°`)];if(d.cross)pieces.push(answerTile('A × B',vectorText(d.cross),'produto vetorial'));$('#vectors-result').innerHTML=`<div class="answer-panel"><div class="answer-summary"><span>A = ${vectorText(d.a)}</span><span>B = ${vectorText(d.b)}</span></div><div class="answer-grid">${pieces.join('')}</div></div>`;}catch(e){toast(e.message);}});
function matrixFrom(id){return $(id).value.trim().split(/\n/).map(line=>line.trim().split(/[ ,;]+/).filter(Boolean).map(Number));}
function matrixCard(title,m){return `<article class="matrix-answer"><h4>${title}<small>${m.length} × ${m[0].length}</small></h4><table>${m.map(row=>`<tr>${row.map(x=>`<td>${fmt(x)}</td>`).join('')}</tr>`).join('')}</table></article>`;}
$('#run-matrices').addEventListener('click',async()=>{try{const d=await post('matrices',{a:matrixFrom('#mat-a'),b:matrixFrom('#mat-b')});const pieces=[];if(d.addition)pieces.push(matrixCard('A + B',d.addition));if(d.subtraction)pieces.push(matrixCard('A − B',d.subtraction));if(d.multiplication)pieces.push(matrixCard('A × B',d.multiplication));pieces.push(matrixCard('Transposta de A',d.transposeA),matrixCard('Transposta de B',d.transposeB));if(d.determinantA!==undefined)pieces.push(answerTile('det(A)',fmt(d.determinantA)));if(d.determinantB!==undefined)pieces.push(answerTile('det(B)',fmt(d.determinantB)));const unavailable=!d.addition||!d.multiplication?'<p class="compat-note">Algumas operações não aparecem porque as dimensões das matrizes não são compatíveis.</p>':'';$('#matrices-result').innerHTML=`<div class="answer-panel"><div class="answer-summary"><span>Matriz A · ${d.a.length} × ${d.a[0].length}</span><span>Matriz B · ${d.b.length} × ${d.b[0].length}</span></div>${unavailable}<div class="matrix-grid">${pieces.join('')}</div></div>`;}catch(e){toast(e.message);}});
const cities={'São Paulo':[-23.5505,-46.6333],'Rio de Janeiro':[-22.9068,-43.1729],'Belo Horizonte':[-19.9167,-43.9345],'Brasília':[-15.7939,-47.8828],'Curitiba':[-25.4284,-49.2733],'Salvador':[-12.9777,-38.5016],'Recife':[-8.0476,-34.8770],'Porto Alegre':[-30.0346,-51.2177],'Fortaleza':[-3.7319,-38.5267],'Manaus':[-3.1190,-60.0217],'Belém':[-1.4558,-48.4902],'Goiânia':[-16.6869,-49.2648],'Florianópolis':[-27.5954,-48.5480],'Vitória':[-20.3155,-40.3128],'Natal':[-5.7793,-35.2009]};
const modeDefaults={car:[80,1.25],plane:[800,1],bus:[70,1.25],walk:[5,1.2],custom:[80,1]};
const modeIcons={car:'🚗',plane:'✈️',bus:'🚌',walk:'🚶',custom:'🚙'};
function updateTravelMode(){const mode=$('#travel-mode').value;$('#travel-speed').value=modeDefaults[mode][0];$('#travel-factor').value=modeDefaults[mode][1];$('#travel-factor').disabled=mode==='plane';$('#travel-badge').textContent={car:'Carro',plane:'Avião',bus:'Ônibus',walk:'A pé',custom:'Personalizado'}[mode];$('#trip-vehicle').textContent=modeIcons[mode];$('#trip-vehicle').setAttribute('aria-label',`Arraste o ícone ${mode==='plane'?'do avião':'do veículo'} para avançar ou voltar no trajeto`);$('#trip-road').classList.toggle('is-flight',mode==='plane');}
$('#travel-mode').addEventListener('change',updateTravelMode);updateTravelMode();
$('#swap-cities').addEventListener('click',()=>{const from=$('#travel-origin'),to=$('#travel-destination'),v=from.value;from.value=to.value;to.value=v;});
let tripAnimation=null;let tripDragging=false;
function setTripProgress(percent){const p=Math.max(0,Math.min(100,percent));$('#trip-progress').value=p;const road=$('#trip-road'),vehicle=$('#trip-vehicle');road.classList.add('scrubbing');vehicle.style.left=`calc(3% + ${p*.85}%)`;}
function animateTrip(){const vehicle=$('#trip-vehicle');if(tripAnimation)tripAnimation.cancel();$('#trip-road').classList.remove('scrubbing');vehicle.style.left='';$('#trip-progress').value=0;vehicle.style.left='3%';tripAnimation=vehicle.animate([{left:'3%'},{left:'88%'}],{duration:3800,easing:'cubic-bezier(.35,.04,.25,1)',fill:'forwards'});tripAnimation.onfinish=()=>{$('#trip-progress').value=100;};}
$('#trip-progress').addEventListener('input',()=>{if(tripAnimation){tripAnimation.cancel();tripAnimation=null;}setTripProgress(Number($('#trip-progress').value));});
const tripVehicle=$('#trip-vehicle'),tripRoad=$('#trip-road');
tripVehicle.addEventListener('pointerdown',e=>{e.preventDefault();if(tripAnimation){tripAnimation.cancel();tripAnimation=null;}tripDragging=true;tripVehicle.setPointerCapture(e.pointerId);tripRoad.classList.add('scrubbing');const r=tripRoad.getBoundingClientRect();setTripProgress((e.clientX-r.left-r.width*.03)/(r.width*.85)*100);});
tripVehicle.addEventListener('pointermove',e=>{if(!tripDragging)return;const r=tripRoad.getBoundingClientRect();setTripProgress((e.clientX-r.left-r.width*.03)/(r.width*.85)*100);});
tripVehicle.addEventListener('pointerup',()=>{tripDragging=false;});tripVehicle.addEventListener('pointercancel',()=>{tripDragging=false;});
$('#run-travel').addEventListener('click',async()=>{try{const mode=$('#travel-mode').value,from=$('#travel-origin').value,to=$('#travel-destination').value;const d=await post('travel',{origin:{lat:cities[from][0],lon:cities[from][1]},destination:{lat:cities[to][0],lon:cities[to][1]},mode,speed:num('#travel-speed'),routeFactor:num('#travel-factor')});const time=d.hours>=1?`${Math.floor(d.hours)} h ${Math.round(d.minutes%60)} min`:`${Math.round(d.minutes)} min`;$('#travel-result').innerHTML=`<div class="trip-results"><div class="trip-route-label">${from}<span>→</span>${to}</div><div class="trip-metrics">${answerTile('Distância estimada',`${fmt(d.distanceKm)} km`,mode==='plane'?'em linha reta':'trajeto terrestre estimado')}${answerTile('Tempo aproximado',time,`${fmt(d.speedKmh)} km/h em média`)}</div><div class="trip-detail">Distância direta entre as cidades: <b>${fmt(d.directKm)} km</b>${mode==='plane'?'':` · fator da rota: <b>${fmt(d.routeFactor)}×</b>`}</div></div>`;$('#trip-road .from').textContent=from;$('#trip-road .to').textContent=to;animateTrip(mode);}catch(e){toast(e.message);}});
