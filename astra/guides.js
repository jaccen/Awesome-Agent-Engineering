'use strict';

const $ = selector => document.querySelector(selector);
const ui = {
  menu: ['规范目录','All guides'],
  explore: ['案例探索','Explore'], guides: ['使用规范','Guides'], saved: ['我的收藏','Bookmarks'],
  submit: ['投稿','Submit'], back: ['返回案例库','Back to gallery'],
  intro: ['选择一份规范，填入项目需求，复制到新对话或已有工程中使用。','Pick a guide, add your brief and paste the prompt into a chat or project.'],
  protocol: ['完整协议','Production protocols'], craft: ['建模与渲染','Modeling and rendering'],
  check: ['验收与优化','Inspection and tuning'], general: ['通用任务','General tasks'],
  search: ['搜索规范或关键词','Search guides'], copy: ['复制完整提示词','Copy full prompt'],
  part: ['复制本节','Copy section'], copied: ['已复制','Copied'],
  task: ['项目需求（选填）','Project brief (optional)'], example: ['填入示例','Use example'],
  empty: ['可填写场景、运行环境和交付要求，复制时会加在提示词开头。','Describe the subject, runtime and deliverable. This goes at the top of the prompt.'],
  remove: ['清空需求','Clear brief'], brief: ['项目需求','Project brief'],
  prompt: ['提示词正文','Prompt'], export: ['下载 TXT','Download TXT'], units: [' 字符',' characters'],
  manual: ['无法自动复制，已选中内容。请使用系统复制功能。','Automatic copy unavailable. Copy the selected text manually.'],
  close: ['关闭','Close'], clear: ['清除搜索','Clear search'], none: ['未找到相关规范','No guides found'],
  credit: ['Astra Lab 社区整理，非官方指南。画质和性能需在目标设备上验证。','Community templates, not official guidance. Validate quality and performance on your target device.'],
  original: ['根据 Director’s 3D Production Protocol 整理，保留核心执行与验收要求。','Adapted from Director’s 3D Production Protocol. The prompts summarize production and inspection criteria.'],
  editorial: ['Astra Lab 编写的通用模板。','A general template by Astra Lab.'],
  load: ['无法读取规范。请打开构建后的 dist/astra/guides.html 或启动本地服务。','Unable to load guides. Open the built dist/astra/guides.html or serve the repository.']
};
const paths = {
  cube:'M12 2 3 7v10l9 5 9-5V7zM3 7l9 5 9-5m-9 5v10',
  film:'M3 3h18v18H3zM7 3v18M17 3v18M3 9h4m10 0h4M3 15h4m10 0h4',
  layers:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
  sphere:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M2 12h20M12 2q-9 10 0 20 9-10 0-20',
  sun:'M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1m0-14-1 1M6 18l-1 1',
  eye:'M2 12q10-15 20 0Q12 27 2 12M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0',
  check:'M4 4h16v16H4zM8 12l3 3 5-6',gauge:'M3 18a10 10 0 1 1 18 0zM12 14l5-5',
  code:'M7 7l-5 5 5 5m10-10 5 5-5 5M14 4l-4 16',compare:'M2 5h8v14H2zM14 5h8v14h-8z',
  search:'M17 17l4 4M19 11a8 8 0 1 1-16 0 8 8 0 1 1 16 0',
  copy:'M9 9h12v12H9zM15 5V3H3v12h2',export:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  right:'M9 5l7 7-7 7'
};
const icon = name => `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[name]}"/></svg>`;
const escapeText = str => str.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const search = $('#find'), task = $('#task');
let lang = new URL(location.href).searchParams.get('lang')==='en'?'en':'zh';
const tr = pair => pair[lang==='zh'?0:1];
const t = key => tr(ui[key]);
let guides, selected, toastTimer;
const briefs = new Map();
const briefKey = () => selected.id + "/" + lang;
const groupOrder = ['protocol','craft','check','general'];

function setup() {
  document.documentElement.lang = lang==='zh'?'zh-Hans':'en';
  document.querySelectorAll('[data-ui]').forEach(el => el.textContent=t(el.dataset.ui));
  document.querySelectorAll('[data-home]').forEach(el => {
    el.href='index.html'+(lang==='en'?'?lang=en':'')+el.dataset.home;
  });
  $('#lang').innerHTML=icon('sphere')+(lang==='zh'?'EN':'中文');
  search.placeholder=t('search');
  search.setAttribute('aria-label',t('search'));
  task.placeholder=t('empty');
  $('#copy-all').innerHTML=icon('copy')+t('copy');
  $('#export').innerHTML=icon('export')+t('export');
  $('#toggle-menu').innerHTML=t('menu')+icon('right');
  render();
}

function promptText() {
  const blocks=selected.sections.map((s,i)=>(i+1)+'. '+s.title[lang]+'\n'+s.text[lang]);
  if(task.value.trim()) blocks.unshift(t('brief')+'\n'+task.value.trim());
  return blocks.join('\n\n');
}

function updateBrief() {
  briefs.set(briefKey(),task.value);
  $('#example').textContent=t(task.value?'remove':'example');
  $('#example').hidden=!task.value&&!selected.example;
  $('#length').textContent=Array.from(promptText()).length+t('units');
}

function render() {
  const words=search.value.trim().toLowerCase().split(/\s+/);
  const items=guides.filter(g=>words.every(word=>g.search.includes(word)));
  $('#reader').hidden=!items.length;
  $('#no-results').hidden=!!items.length;
  selected=items.find(g=>g.id===location.hash.slice(1))||items[0];
  $('#catalog').innerHTML=groupOrder.map(group=>{
    const matches=items.filter(g=>g.group===group);
    if(!matches.length) return '';
    return `<h3>${t(group)} <span>${matches.length}</span></h3>`+matches.map(g=>
      `<a href="#${g.id}" ${g===selected?'aria-current="true"':''}>
        ${icon(g.icon)}<span>${escapeText(g.title[lang])}${g.version?' '+g.version:''}</span>${icon('right')}
      </a>`).join('');
  }).join('');
  if(!selected) return;
  document.title=selected.title[lang]+' · GPT-6.3 '+t('guides');
  $('#guide-title').textContent=selected.title[lang];
  $('#version').hidden=!selected.version;
  $('#version').textContent=selected.version;
  $('#description').textContent=selected.summary[lang];
  $('#source').textContent=t(selected.group==='general'?'editorial':'original');
  task.value=briefs.get(briefKey())||'';
  updateBrief();
  $('#sections').innerHTML=selected.sections.map((s,i)=>
    `<section><div class="part"><span>${String(i+1).padStart(2,'0')}</span>
     <h3>${escapeText(s.title[lang])}</h3>
     <button data-part="${i}" title="${t('part')}" aria-label="${t('part')} ${i+1}">${icon('copy')}</button></div>
     <p>${escapeText(s.text[lang])}</p></section>`).join('');
}

async function copy(text) {
  try {
    await navigator.clipboard.writeText(text);
    $('#toast').textContent=t('copied')+' · '+Array.from(text).length+t('units');
    clearTimeout(toastTimer);
    toastTimer=setTimeout(()=>$('#toast').textContent='',1900);
  } catch {
    const field=$('#manual textarea');
    field.value=text;
    $('#manual').showModal();
    field.focus();
    field.select();
  }
}

function download() {
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([promptText()],{type:'text/plain;charset=utf-8'}));
  a.download='astra-'+selected.id+'-'+lang+'.txt';
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
}

async function init() {
  guides=window.ASTRA_GUIDES || await (await fetch('../data/specials/astra-guides.json')).json();
  for(const g of guides) g.search=JSON.stringify([g.title,g.summary,g.version,g.example,g.sections,ui[g.group]]).toLowerCase();
  $('#lookup').insertAdjacentHTML('afterbegin',icon('search'));
  setup();
  $('#lang').onclick=()=>{
    lang=lang==='en'?'zh':'en';
    const url=new URL(location.href);
    url.searchParams.set('lang',lang==='zh'?'zh-Hans':'en');
    history.replaceState(null,'',url);
    setup();
  };
  $('nav .active').onclick=e=>{e.preventDefault();search.value='';render();window.scrollTo(0,0);};
  const menu=$('#toggle-menu');
  menu.onclick=()=>menu.setAttribute('aria-expanded',menu.getAttribute('aria-expanded')!=='true');
  search.oninput=()=>{
    menu.setAttribute('aria-expanded',Boolean(search.value));
    render();
  };
  $('#clear').onclick=()=>{search.value='';render();search.focus();};
  document.addEventListener('keydown',e=>{
    if(e.key==='/'&&!e.metaKey&&!e.altKey&&!e.ctrlKey&&!e.target.matches('input,textarea')){
      e.preventDefault();search.focus();
    }
  });
  task.oninput=updateBrief;
  $('#example').onclick=()=>{task.value=task.value?'':selected.example[lang];updateBrief();task.focus();};
  $('#copy-all').onclick=()=>copy(promptText());
  $('#export').onclick=download;
  $('#sections').onclick=e=>{
    const b=e.target.closest('[data-part]');
    if(!b) return;
    const part=selected.sections[b.dataset.part];
    copy(part.title[lang]+'\n'+part.text[lang]);
  };
  function navigate() {
    search.value='';
    menu.setAttribute('aria-expanded','false');
    render();
    $('#reader').scrollIntoView({block:'start'});
  }
  $('#catalog').onclick=e=>{
    const link=e.target.closest('a');
    if(!link||e.ctrlKey||e.metaKey||e.shiftKey) return;
    e.preventDefault();
    history.pushState(null,'',link.href);
    menu.setAttribute('aria-expanded','false');
    render();
    if(matchMedia('(max-width: 760px)').matches || $('#reader').getBoundingClientRect().top<0)
      $('#reader').scrollIntoView({block:'start'});
  };
  window.onhashchange=navigate;
}
init().catch(error=>{console.error(error);$('#catalog').textContent=t('load');});
