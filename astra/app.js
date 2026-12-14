'use strict';
const $ = s => document.querySelector(s);
const paths = {
  all:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  list:'M4 5h1m4 0h12M4 12h1m4 0h12M4 19h1m4 0h12',
  search:'M17 17l4 4M19 11a8 8 0 1 1-16 0 8 8 0 1 1 16 0',
  '3d':'M12 2 3 7v10l9 5 9-5V7zM3 7l9 5 9-5m-9 5v10',
  game:'M8 6h8q4 0 5 5l1 6q0 5-4 2l-3-3H9l-3 3q-4 3-4-2l1-6q1-5 5-5M6 11h4m-2-2v4m7-1h.2m2-2h.2',
  ui:'M5 4h14q2 0 2 2v12q0 2-2 2H5q-2 0-2-2V6q0-2 2-2M3 9h18M9 9v11',
  code:'M7 7l-5 5 5 5m10-10 5 5-5 5M14 4l-4 16',
  video:'M4 5h10q2 0 2 2v10q0 2-2 2H4q-2 0-2-2V7q0-2 2-2M16 10l6-4v12l-6-4',
  test:'M9 3h6M10 3v6L4 19q-1 2 2 2h12q3 0 2-2L14 9V3M7 14h10',
  saved:'M5 21V5q0-2 2-2h10q2 0 2 2v16l-7-5z',
  lang:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M2 12h20M12 2q-9 10 0 20 9-10 0-20',
  layers:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
  authors:'M12 8a4 4 0 1 1-8 0 4 4 0 0 1 8 0M1 20q0-6 7-6t7 6M16 4q6 4 0 8m2 3q5 1 5 5',
  sort:'M4 6h12M4 11h8M4 16h5m9-6v11m-3-3 3 3 3-3',
  down:'M6 9l6 6 6-6', close:'M5 5l14 14M19 5 5 19',
  external:'M6 18 18 6M6 6h12v12', play:'M6 4v16l14-8z',
  share:'M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-2 2m3 4a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l2-2',
  download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  left:'M15 5l-7 7 7 7',right:'M9 5l7 7-7 7'
};
function icon(key) {
  return `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[key]}"/></svg>`;
}
const labels = {
  guides:['使用规范','Guides'],
  explore:['案例探索','Explore'], saved:['我的收藏','Bookmarks'], heading:['案例库','Gallery'],
  all:['全部案例','All'], game:['游戏互动','Games'], '3d':['3D 世界','3D'], video:['影音创作','Media'],
  ui:['界面设计','Design'], code:['编程开发','Code'], test:['能力评测','Tests'],
  layers:['个案例','cases'], authors:['位创作者','creators'], types:['个分类','categories'],
  search:['搜索案例、作者、关键词…','Search projects, creators or keywords…'],
  sort:['排序','Sort'], featured:['精选优先','Featured'], latest:['最新发布','Newest'], duration:['视频最长','Longest'],
  grid:['网格视图','Grid view'],list:['列表视图','List view'], download:['导出收藏','Export'],
  contribute:['投稿指南','Contribute'], credit:['案例来源见详情，模型分工依据作者说明，本站未独立复跑。','See each case for sources. Model roles are reported by creators and have not been independently reproduced.'],
  submitCase:['投稿','Submit'], submitTitle:['投稿到 Astra Lab','Submit to Astra Lab'],
  submitNotice:['下一步将在 GitHub 打开草稿。登录并确认提交后，投稿会公开显示在 Issues 中，经 @jaccen 审核后才会收录。请勿填写隐私信息或密钥。','Continue to GitHub, sign in and submit the draft there. Issues are public. Only projects reviewed and accepted by @jaccen enter the gallery. Leave out private information and secrets.'],
  workTitle:['作品名称','Project title'], creator:['创作者署名','Creator name or handle'],
  category:['作品分类','Category'], choose:['请选择','Select one'],
  workSource:['原帖或项目链接','Original post or project URL'],
  workRole:['作品亮点与 GPT-6.3 Astra 的分工','What did you build and how did GPT-6.3 Astra help?'],
  roleHint:['描述一个可观察的效果，说明 Astra 和其他工具各做了什么。','Describe a visible result and the roles of Astra and other tools.'],
  workDemo:['演示、视频或源码链接（选填）','Demo, video or code URL (optional)'],
  queue:['查看待审投稿','Open submissions'], continueSubmit:['前往 GitHub 确认 ↗','Continue to GitHub ↗'],
  publicUrl:['请使用不含登录凭据的公开 HTTPS 链接。','Use a public HTTPS link without embedded credentials.'],
  requiredText:['请填写作品效果和 Astra 的分工。','Describe the result and Astra’s role.'],
  reset:['清除筛选','Reset filters'], count:['个匹配案例','matching cases'],
  hint:['收藏仅保存在当前浏览器','Bookmarks are stored in this browser only'],
  notes:['我的备注','My notes'], status:['验证进度','Review status'],
  todo:['待验证','To check'],done:['已验证','Checked'], revisit:['需复查','Revisit'],
  any:['全部进度','All statuses'],noteHint:['记录试用结果或待核对的问题，自动保存在当前浏览器。','Record findings or questions. Saved automatically in this browser.'],
  local:['复制原文链接','Copy source URL'],
  empty:['还没有收藏，点击案例右上角的书签即可保存。','Select a bookmark on a case to save it here.'],
  none:['没有匹配的案例，试试其他关键词。','No matches. Try different keywords.'],
  add:['收藏','Save'],remove:['取消收藏','Remove bookmark'],source:['查看原文','Original post'],
  analysis:['创作解析','How it works'],check:['动手验证','Try it'],prompt:['试做提示词 · 本站编写','Practice prompt by the editors'],
  close:['关闭','Close'],share:['复制链接','Copy link'], copied:['链接已复制','Link copied'],
  left:['上一个','Previous'],right:['下一个','Next'], failure:['视频暂时无法播放，打开作者原文','Video unavailable. Open the original source'],
  load:['无法读取案例，请用本地服务器打开，或运行构建脚本后打开 dist/astra/index.html。','Unable to load cases. Serve the repository or open dist/astra/index.html after building.'],
  storage:['无法写入浏览器，收藏仅本次有效','Storage unavailable. Changes last until refresh.']
};
const esc = value => String(value).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const params = new URLSearchParams(location.search);
let lang = params.get('lang')==='en' ? 'en' : 'zh';
const t = key => labels[key][lang==='zh'?0:1];
const categories = ['all','3d','game','video','ui','code','test'];
const priority = ['hushang-wangui','sky-circuit','strata','mosslight','sprite-stacking','crystal-palace','lanternfall','slopwater','arm-demo','aetheria','sutro-baths','tennis','rose-window'];
const dialog = $('#case-dialog'), submission = $('#submission'), gallery = $('#gallery'), query = $('#query');
const storageKey = 'astra63.bookmarks.v1';
const notesKey = 'astra63.notes.v1';
const stages=['todo','done','revisit'];
let notes={}, stage='any';
try { notes = JSON.parse(localStorage.getItem(notesKey)) || {}; } catch {}
function progress(id) {
  return stages.includes(notes[id]?.stage) ? notes[id].stage : 'todo';
}
function editor(id) {
  return `<section class="editor"><label>${t('status')}<select id="stage">
    ${stages.map(k=>`<option value="${k}" ${progress(id)===k?'selected':''}>${t(k)}</option>`).join('')}
    </select></label><label for="notes">${t('notes')}</label>
    <textarea id="notes" maxlength="3000" placeholder="${t('noteHint')}">${esc(notes[id]?.text||'')}</textarea></section>`;
}
function updateNotes() {
  notes[current.id]={stage:$('#stage').value,text:$('#notes').value};
  try {localStorage.setItem(notesKey,JSON.stringify(notes));}
  catch {
    if(!$('.editor output')) {
      const warning=document.createElement('output');
      warning.textContent=t('storage');
      $('.editor').append(warning);
    }
  }
}
let saved = new Set();
try { saved = new Set(JSON.parse(localStorage.getItem(storageKey))); } catch {}
let cases = [], results = [], filter = 'all', bookmarks = false, view = 'grid', current, timer;
function notify(msg) {
  $('#toast').textContent=msg;
  clearTimeout(timer);
  timer=setTimeout(()=>$('#toast').textContent='',2200);
}
function setup() {
  $('#guides-link').href=lang==='en'?'guides.html?lang=en':'guides.html';
  document.documentElement.lang = lang==='zh'?'zh-Hans':'en';
  document.title='GPT-6.3 Astra '+t('heading')+' · Astra Lab';
  for(const el of document.querySelectorAll('[data-key]')) el.textContent=t(el.dataset.key);
  $('#lang').innerHTML=icon('lang')+(lang==='zh'?'EN':'中文');
  $('#credit').textContent=t('credit');
  $('#contribute').innerHTML=t('contribute')+icon('external');
  $('#dismiss').setAttribute('aria-label',t('close'));
  $('#work-role').placeholder=t('roleHint');
  const category=$('#work-category'), choice=category.value;
  category.innerHTML='<option value="">'+t('choose')+'</option>'+
    categories.slice(1).map(k=>`<option value="${k}">${t(k)}</option>`).join('');
  category.value=choice;
  $('.stats').innerHTML=[['layers', cases.length],['authors',new Set(cases.map(c=>c.author)).size],['types',new Set(cases.map(c=>c.category)).size]]
    .map(([k,n])=>`<span>${icon(k==='types'?'all':k)}<b>${n}</b> ${t(k)}</span>`).join('');
  query.placeholder=t('search');
  query.setAttribute('aria-label',t('search'));
  $('#filters').innerHTML=categories.map(k=>`<button data-cat="${k}">${icon(k)}${t(k)}</button>`).join('');
  const sort=$('#sort'), selected=sort.value;
  sort.innerHTML=['featured','latest','duration'].map(k=>`<option value="${k}">${t(k)}</option>`).join('');
  sort.setAttribute('aria-label',t('sort'));
  if(selected) sort.value=selected;
  $('#download').innerHTML=icon('download')+t('download');
  $('#views').innerHTML=['grid','list'].map(k=>`<button data-view="${k}" aria-label="${t(k)}" title="${t(k)}">${icon(k==='grid'?'all':k)}</button>`).join('');
  render();
}
function saveButton(c) {
  const label=t(saved.has(c.id)?'remove':'add');
  return `<button type="button" class="save" aria-pressed="${saved.has(c.id)}" data-save="${c.id}" title="${label}" aria-label="${label} · ${esc(c[lang].title)}">${icon('saved')}</button>`;
}
function author(c) {
  return `<div class="by"><span>${esc(c.author)}</span><time>${c.published}</time></div>`;
}
function cover(c,lazy) {
  return `<img src="${esc(c.preview||c.cover)}" alt="" ${lazy?'loading="lazy"':''} referrerpolicy="no-referrer">`;
}
function card(c,i) {
  const item=c[lang], seconds=c.duration;
  const time=seconds?`${Math.floor(seconds/60)}:${String(seconds%60).padStart(2,'0')}`:'';
  return `<article>
    <div class="media">${icon(c.category)}${cover(c,i>5)}
      <span class="badge">${icon(c.category)}${t(c.category)}</span>
      ${c.video?`<span class="play">${icon('play')}${time}</span>`:''}
    </div>
    <div class="body"><h2><button data-open="${c.id}">${esc(item.title)}</button></h2>
      <p>${bookmarks?'<strong>'+t(progress(c.id))+' · </strong>':''}${esc((bookmarks&&notes[c.id]?.text)||item.result)}</p>${author(c)}</div>${saveButton(c)}
  </article>`;
}
function render() {
  const words=query.value.toLowerCase().trim().split(/\s+/);
  results=cases.filter(c=>(!bookmarks||saved.has(c.id)) && (filter==='all'||filter===c.category)
    && (!bookmarks||stage==='any'||progress(c.id)===stage)
    && words.every(w=>c.search.includes(w)||(bookmarks&&notes[c.id]?.text?.toLowerCase().includes(w))));
  if($('#sort').value==='latest') results.sort((a,b)=>b.published.localeCompare(a.published));
  if($('#sort').value==='duration') results.sort((a,b)=>(b.duration||0)-(a.duration||0));
  $('#explore').classList.toggle('active',!bookmarks);
  $('#saved').classList.toggle('active',bookmarks);
  $('#download').hidden=!bookmarks||!cases.some(c=>saved.has(c.id));
  for(const b of document.querySelectorAll('[data-cat]')) b.setAttribute('aria-pressed',b.dataset.cat===filter);
  for(const b of document.querySelectorAll('[data-view]')) b.setAttribute('aria-pressed',b.dataset.view===view);
  $('#review').hidden=!bookmarks;
  if(bookmarks) $('#review').innerHTML=['any',...stages].map(k=>`<button data-stage="${k}" aria-pressed="${k===stage}">${t(k)}</button>`).join('');
  const filtered=!!words[0]||filter!=='all'||stage!=='any';
  $('.context').hidden=!filtered&&!bookmarks;
  $('.context span').textContent=results.length+' '+t('count')+(bookmarks?' · '+t('hint'):'');
  $('#reset').textContent=t('reset');
  $('#reset').hidden=!filtered;
  gallery.className=view;
  gallery.innerHTML=results.map(card).join('');
  $('.empty').hidden=!!results.length;
  $('.empty').textContent=t(bookmarks&&!filtered?'empty':'none');
}
function reset() {
  filter='all'; stage='any'; query.value=''; $('#filters').scrollLeft=0; render();
}
function openCase(id, replace=false) {
  const c=cases.find(x=>x.id===id);
  if(!c) return;
  current=c;
  const item=c[lang];
  const external=(url,label)=>`<a href="${esc(url)}" target="_blank" rel="noopener noreferrer">${esc(label)}${icon('external')}</a>`;
  const index=results.indexOf(c);
  const shareText=t(location.protocol==='file:'?'local':'share');
  const step=k=>`<button data-step="${k}" aria-label="${t(k)}">${icon(k)}</button>`;
  $('#detail').innerHTML=`<div class="modalbar">
    ${index>=0&&results.length>1?step('left')+(index+1)+' / '+results.length+step('right'):''}
    ${saveButton(c)}<button id="share" title="${shareText}" aria-label="${shareText}">${icon('share')}</button>
    <button id="close" aria-label="${t('close')}">${icon('close')}</button></div>
    <div class="preview">${c.video?`<video controls playsinline preload="none" poster="${esc(c.preview||c.cover)}" src="${esc(c.video)}"></video>`:cover(c,false)}</div>
    <div class="info"><h2 id="case-title">${esc(item.title)}</h2>${author(c)}
    <p>${esc(item.result)}</p>
    <div class="links">${external(c.source,c.source.includes('github.com')?'GitHub':t('source'))}${c.links.map(l=>external(l.url,l[lang])).join('')}</div>
    <div id="edit">${saved.has(c.id)?editor(c.id):''}</div>
    ${['analysis','check','prompt'].filter(k=>item[k]).map(k=>`<h3>${t(k)}</h3><p>${esc(item[k])}</p>`).join('')}
    </div>`;
  const video=$('video');
  if(video) video.onerror=()=>{
    if(!video.isConnected) return;
    video.parentElement.innerHTML=cover(c,false)+external(c.source,t('failure'));
  };
  dialog.setAttribute('aria-labelledby','case-title');
  if(!dialog.open) dialog.showModal();
  dialog.scrollTop=0;
  if(location.hash!=='#'+id) {
    if(replace) history.replaceState(history.state,'','#'+id);
    else history.pushState({caseOpen:true},'','#'+id);
  }
}
function closeCase() {
  if(history.state?.caseOpen) history.back();
  else {
    history.replaceState(null,'',location.href.split('#')[0]);
    syncHash();
  }
}
function syncHash() {
  const id=location.hash.slice(1);
  if(cases.some(c=>c.id===id)) openCase(id);
  else {
    dialog.close(); $('#detail').replaceChildren(); current=null;
    if(bookmarks) render();
  }
}
function step(direction) {
  const i=results.indexOf(current);
  if(results.length>1 && i>=0) openCase(results[(i+(direction==='left'?-1:1)+results.length)%results.length].id,true);
}
function toggleSave(id) {
  if(saved.has(id)) saved.delete(id); else saved.add(id);
  if(current) $('#edit').innerHTML=saved.has(id)?editor(id):'';
  try {localStorage.setItem(storageKey,JSON.stringify([...saved]));}
  catch {notify(t('storage'));}
  if(bookmarks && current) closeCase();
  if(bookmarks) render();
  else for(const el of document.querySelectorAll('[data-save="'+id+'"]')) {
    const focused=document.activeElement===el;
    const parent=el.parentElement;
    el.outerHTML=saveButton(cases.find(c=>c.id===id));
    if(focused) parent.querySelector('.save').focus({preventScroll:true});
  }
}
function download() {
  const data=cases.filter(c=>saved.has(c.id)).map(({search,preview,...c})=>({
    ...c, review:{status:progress(c.id),notes:notes[c.id]?.text||''}
  }));
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));
  a.download='astra-bookmarks.json';a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
}
async function share() {
  const url=location.protocol==='file:' ? current.source : location.href;
  try { await navigator.clipboard.writeText(url); $('#share').textContent=t('copied'); }
  catch { window.prompt(t('share'),url); }
}
function prepareSubmission(event) {
  const form=event.currentTarget;
  for(const input of [$('#work-source'),$('#work-demo')]) {
    if(!input.value) continue;
    const url=new URL(input.value);
    if(url.protocol!=='https:' || url.username || url.password) input.setCustomValidity(t('publicUrl'));
  }
  const role=$('#work-role');
  if(!role.value.trim()) role.setCustomValidity(t('requiredText'));
  if(!form.reportValidity()) return event.preventDefault();
  // Only the two named fields travel to the GitHub draft. Issues never feed the gallery.
  form.elements.title.value='[Astra] '+$('#work-title').value.trim();
  const fields=[['creator','creator'],['category','work-category'],['workSource','work-source'],
    ['workRole','work-role'],['workDemo','work-demo']];
  form.elements.body.value=fields.map(([key,id])=>{
    const value=$('#'+id).value.trim();
    return value ? `### ${t(key)}\n\n${key==='category'?t(value):value}` : '';
  }).filter(Boolean).join('\n\n');
}
function listen() {
  $('#submit-case').onclick=()=>submission.showModal();
  $('#dismiss').onclick=()=>submission.close();
  submission.onclick=e=>{if(e.target===submission) submission.close();};
  submission.oninput=e=>e.target.setCustomValidity('');
  $('#submission form').onsubmit=prepareSubmission;
  $('.search').insertAdjacentHTML('afterbegin',icon('search'));
  $('.sort').insertAdjacentHTML('afterbegin',icon('sort'));
  $('.sort').insertAdjacentHTML('beforeend',icon('down'));
  query.oninput=render; $('#sort').onchange=render;
  $('#reset').onclick=reset; $('#download').onclick=download;
  $('#explore').onclick=()=>{bookmarks=false;reset();};
  $('.brand').onclick=e=>{e.preventDefault();$('#explore').click();};
  dialog.oninput=e=>{if(e.target.matches('#stage,#notes')) updateNotes();};
  $('#saved').onclick=()=>{bookmarks=true;reset();};
  $('#lang').onclick=()=>{
    lang=lang==='zh'?'en':'zh';
    const url=new URL(location.href);
    url.searchParams.set('lang',lang==='zh'?'zh-Hans':'en');
    history.replaceState(null,'',url);setup();
  };
  document.addEventListener('click',e=>{
    if(e.target===dialog) return closeCase();
    const b=e.target.closest('button');if(!b)return;
    const {cat,view:mode,open,save,step:dir}=b.dataset;
    if(cat){filter=cat;render();}
    if(b.dataset.stage){stage=b.dataset.stage;render();}
    if(mode){view=mode;render();}
    if(open) openCase(open);
    if(save) toggleSave(save);
    if(dir) step(dir);
    if(b.id==='close') closeCase();
    if(b.id==='share') share();
  });
  document.addEventListener('keydown',e=>{
    if(submission.open||e.metaKey||e.ctrlKey||e.altKey)return;
    if(dialog.open) {
      if(!e.target.matches('video,textarea,select') && ['ArrowLeft','ArrowRight'].includes(e.key)) step(e.key==='ArrowLeft'?'left':'right');
    } else if(e.key==='/' && e.target!==query) {e.preventDefault();query.focus();}
  });
  dialog.oncancel=e=>{e.preventDefault();closeCase();};
  window.onhashchange=syncHash;
  document.addEventListener('error',e=>{
    if(e.target.matches?.('.media img')) e.target.hidden=true;
  },true);
}
async function start() {
  const data=window.ASTRA_CASES || await (await fetch('../data/specials/gpt-6.3-astra.json')).json();
  const order=c=>priority.includes(c.id)?priority.indexOf(c.id):priority.length;
  cases=data.map(c=>({...c,search:JSON.stringify([c.id,c.zh,c.en,c.author,c.links,labels[c.category]]).toLowerCase()}));
  cases.sort((a,b)=>order(a)-order(b));
  const entry=location.hash;
  if(entry==='#bookmarks'||entry==='#submit') {
    bookmarks=entry==='#bookmarks';
    history.replaceState(null,'',location.href.split('#')[0]);
  }
  listen();setup();syncHash();
  if(entry==='#submit') submission.showModal();
}
start().catch(error=>{console.error(error);gallery.textContent=t('load');});

