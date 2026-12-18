(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const root = document.documentElement;
  const categories = [{id:'all', name:'전체'}, ...(window.CATEGORIES || [])];
  const data = window.MATERIALS || [];
  const status = {play:'바로 하기', pc:'교실 PC 필요', soon:'준비 중'};
  const photos = {
    '부루마블 세계여행':'tour', '텔레스트레이션 온라인':'draw', '딕싯 온라인':'story',
    '무역놀이 온라인':'trade', '둘리와보거스TV':'tops',
    '경복궁':'palace', '좌표 건축실':'lab'
  };
  const fallback = {game:'game', origami:'tops', quiz:'draw', math:'tour', science:'draw'};
  const icons = {
    all: '<g fill="currentColor"><rect x="3" y="3" width="8" height="8" rx="1.7"/><rect x="15" y="3" width="8" height="8" rx="1.7"/><rect x="3" y="15" width="8" height="8" rx="1.7"/><rect x="15" y="15" width="8" height="8" rx="1.7"/></g>',
    game:'<path fill="#91cfff" d="M8 6h10q4 0 5 6l1 6q0 5-4 3l-4-4h-6l-4 4q-4 2-4-3l1-6q1-6 5-6Z"/><path stroke="#202323" d="M6 12h5m-2.5-2.5v5m7-2h.1m3-2h.1"/>',
    quiz:'<path fill="#ffa694" d="M23 12c0 6-5 9-11 9L6 24l1-5a9 9 0 0 1-4-7C3 6 7 3 13 3s10 4 10 9Z"/><path stroke="#292621" d="M10.5 9a2.6 2.6 0 1 1 4 2.4Q13 12 13 13.5m0 3h.1"/>',
    minecraft:'<path fill="#cc9870" d="M3 7 13 2l10 5v12l-10 5-10-5Z"/><path fill="#88ce79" d="M3 7 13 2l10 5v6l-3 1v-2l-3 2v2l-4 2-4-2v-3l-3-1v2l-3-2Z"/><path d="m3 7 10 5 10-5M13 12v12"/>',
    origami:'<path fill="#ffbc63" d="m2 11 22-8-9 20-4-8Z"/><path d="m8 14-1 7 5-4m-4-3L24 3 11 15"/>',
    math:'<rect fill="#cbb3fa" x="5" y="2" width="16" height="22" rx="3"/><rect fill="white" x="8.5" y="5.5" width="9" height="4" rx="1"/><path stroke="#292621" d="M9 14h.1m4 0h.1m4 0h.1M9 18.5h.1m4 0h.1m4 0V17"/>',
    science:'<path fill="#92ddcc" d="M10 3v7L3 20q-1 3 2 3h16q3 0 2-3l-7-10V3Z"/><path fill="white" d="M10 3v7l-3 4q3 2 6 0t6 0l-3-4V3"/><path d="M8 3h10m-8 16h.1m6-1h.1"/>'
  };
  const clips = [
    [1,'tGJ2w59GyWA','알록달록 종이팽이 접기','페이퍼블레이드 디럭스 7권'],
    [25,'SGnq5sgPf9Y','막힌 길을 뚫어라! 러시아워','자동차를 움직여 길을 내는 보드게임'],
    [4,'uLcptP28Chw','책상 위에서 벌이는 축구 한판','둘이서 즐기는 테이블 축구'],
    [15,'Rqwaj09Wzsc','10초 만에 팽이 틀을 만들 수 있을까?','페이퍼블레이드 프레임 만들기'],
    [26,'ZedWyaPpfso','커다란 종이팽이 만들기','메가 페이퍼블레이드 접기'],
    [0,'qVJHtNn0qGc','가장 오래 도는 팽이를 찾아라!','페이퍼블레이드 디럭스 7권 대결']
  ];
  let category = 'all', onlySaved = false, favorites = new Set(), toastTimeout;
  const tags = new Set();
  const storageKey = 'playground.saved.v1';
  try { favorites = new Set(JSON.parse(localStorage.getItem(storageKey) || '[]')) } catch {}
  const add = (parent, tag, cls='', text='') => {
    const el = document.createElement(tag);
    el.className = cls;
    el.textContent = text;
    parent.append(el);
    return el;
  };
  function icon(el, name) {
    el.insertAdjacentHTML('beforeend', '<svg class="icon" aria-hidden="true"><use href="#'+name+'"/></svg>');
  }
  function press(el,on){el.setAttribute('aria-pressed',String(on))}
  function toast(text){
    clearTimeout(toastTimeout);
    $('toast').textContent = text;
    $('toast').hidden = false;
    toastTimeout = setTimeout(() => $('toast').hidden = true, 2200);
  }
  function reset() {
    tags.clear(); category = 'all'; onlySaved = false; $('q').value = '';
    apply();
  }
  const normalize = value => value.toLowerCase().replace(/\s+/g,'');
  function resourceLink(parent, title, [label,url], sameTab = false) {
    const a = add(parent,'a','',label);
    a.href = location.protocol === 'file:' && !url.includes('://') && url.endsWith('/') ? url+'index.html' : url;
    if (sameTab) {
      a.setAttribute('aria-label', title+' '+label);
      a.addEventListener('click', () => {
        try {
          history.replaceState({ ...history.state, library: {
            category, onlySaved, tags:[...tags], term:$('q').value,
            expanded:!$('options').hidden, scroll:$('cats').scrollLeft, y:scrollY
          }}, '');
        } catch {}
      });
    } else if (/\.(mcworld|zip)$/i.test(url)) {
      a.download = '';
      a.setAttribute('aria-label',title+' '+label+' 다운로드');
    } else {
      a.setAttribute('aria-label',title+' '+label+' (새 창)');
      a.target='_blank'; a.rel='noopener';
    }
    return a;
  }
  const items = data.map(m => {
    const labels = Object.values(m.filters || {}).flat();
    const key = m.id || m.links?.[0]?.[1] || m.title;
    const card = add($('list'),'article','card '+(m.status || 'soon'));
    const thumb = add(card,'div','thumb');
    const image = add(thumb,'img');
    image.alt = '';
    image.onerror = () => {image.onerror = null; image.src = 'assets/game.webp'};
    const preview = (m.links || []).find(([,url]) => /\.(png|jpe?g|webp)$/i.test(url));
    image.src = m.image || preview?.[1] || 'assets/'+(photos[m.title] || fallback[m.cat] || 'game')+'.webp';
    if(m.cat === 'minecraft') image.loading='lazy';
    const state = status[m.status] || status.soon;
    add(thumb,'span','badge',state);
    const save = add(card,'button','save');
    icon(save,'bookmark');
    save.addEventListener('click',() => {
      const on = !favorites.has(key);
      if (on) favorites.add(key); else favorites.delete(key);
      apply();
      try {
        localStorage.setItem(storageKey,JSON.stringify([...favorites]));
        toast(on?'이 브라우저에 자료를 저장했어요.':'저장한 자료에서 뺐어요.');
      } catch {toast('브라우저 설정 때문에 이 창에서만 기억할 수 있어요.')}
      if (card.hidden) $('saved').focus({preventScroll:true});
    });
    const body = add(card,'div','details');
    add(body,'h3','',m.title);
    add(body,'p','',m.desc);
    const meta = add(body,'div','meta');
    (m.chips || []).slice(0,3).forEach(t => add(meta,'span','',t));
    const actions = add(body,'div','actions');
    if (m.page) {
      icon(resourceLink(actions,m.title,['월드 살펴보기',m.page],true),'right');
    } else for(const link of m.links || []) {
      const a = resourceLink(actions,m.title,link);
      icon(a,a.hasAttribute('download') ? 'download' : 'external');
    }
    if (!m.page && (m.help?.length || m.more?.length)) {
      const help = add(body,'details','instructions');
      const summary = add(help,'summary','','사용 방법');
      summary.setAttribute('aria-label',m.title+' 사용 방법');
      if(m.help?.length) {
        const ol = add(help,'ol');
        m.help.forEach(step => add(ol,'li','',step));
      }
      const extras = add(help,'div','extras');
      for (const link of m.more || []) resourceLink(extras,m.title,link);
    }
    const categoryName = categories.find(c => c.id === m.cat)?.name || '';
    const text = normalize([m.title, m.desc, state, categoryName, ...(m.chips||[]), ...labels].join(' '));
    return {m,key,card,labels,save,text};
  });

  for(const c of categories) {
    const b = add($('cats'),'button','cat');
    b.dataset.cat = c.id;
    b.innerHTML = '<svg aria-hidden="true" viewBox="0 0 26 26">'+(icons[c.id] || icons.all)+'</svg>';
    b.append(c.name);
    b.addEventListener('click',() => {
      category = c.id;
      apply();
      if(matchMedia('(max-width:1023px)').matches) {
        const menu = $('cats');
        menu.scrollLeft += b.getBoundingClientRect().left + b.offsetWidth/2 - innerWidth/2;
      }
    });
  }
  const axes = new Set(['교과','대상','준비물',...data.flatMap(m => Object.keys(m.filters || {}))]);
  for(const axis of axes) {
    const used = new Set(data.flatMap(m => m.filters?.[axis] || []));
    if(!used.size) continue;
    const group = add($('options'),'div','axis');
    group.setAttribute('role','group');
    group.setAttribute('aria-label',axis);
    add(group,'strong','',axis);
    const choices = add(group,'div');
    for(const tag of used) {
      const b = add(choices,'button','chip',tag);
      b.dataset.tag = tag;
      b.addEventListener('click',() => {
        if(tags.has(tag)) tags.delete(tag); else tags.add(tag);
        apply();
      });
    }
  }
  function activeLabel(label,clear){
    const b = add($('active'),'button','',label);
    b.setAttribute('aria-label',label+' 조건 지우기');
    icon(b,'close');
    b.addEventListener('click',() => {clear();apply()});
  }
  function apply() {
    const term = $('q').value.trim();
    const words = term.toLowerCase().split(/\s+/);
    const current = categories.find(c => c.id === category);
    let n = 0;
    for(const {m,key,card,save,labels,text} of items) {
      const marked = favorites.has(key);
      press(save,marked);
      save.title = marked?'저장 취소':'이 브라우저에 저장';
      save.setAttribute('aria-label',m.title+' '+save.title);
      card.hidden = !((category === 'all' || category === m.cat)
        && (!onlySaved || marked) && [...tags].every(t => labels.includes(t))
        && words.every(w => text.includes(w)));
      if(!card.hidden) n++;
    }
    $('heading').textContent = onlySaved ? '저장한 자료' : category === 'all' ? '전체 자료' : current.name;
    $('count').textContent = n+'개';
    press($('saved'),onlySaved);
    $('filterCount').textContent = tags.size || '';
    $('filter').classList.toggle('hasTags',tags.size>0);
    $('active').replaceChildren();
    if(onlySaved && category !== 'all') activeLabel(current.name,() => category='all');
    if(term) activeLabel('“'+term+'”',() => $('q').value='');
    tags.forEach(t => activeLabel(t,()=>tags.delete(t)));
    $('summary').hidden = !(term || tags.size || onlySaved && category !== 'all');
    $('empty').hidden = n>0;
    const missing = category !== 'all' && !items.some(i => i.m.cat === category);
    const noSaves = onlySaved && !items.some(i => favorites.has(i.key));
    $('empty').querySelector('h3').textContent = noSaves ? '아직 저장한 자료가 없어요.' : missing ? current.name+' 자료를 준비하고 있어요.' : '조건에 맞는 자료가 없어요.';
    $('empty').querySelector('p').textContent = noSaves ? '사진 위의 책갈피를 눌러 자주 쓰는 자료를 모아 보세요.' : missing ? '먼저 다른 수업 자료를 둘러보세요.' : '검색어나 필터를 바꿔 보세요.';
    if(current.bg) root.style.setProperty('--canvas',current.bg); else root.style.removeProperty('--canvas');
    document.querySelectorAll('.cat').forEach(b => press(b,b.dataset.cat === category));
    document.querySelectorAll('.chip').forEach(b => press(b,tags.has(b.dataset.tag)));
  }
  $('q').addEventListener('input',apply);
  $('search').addEventListener('submit',e => {
    e.preventDefault();apply();
    $('q').blur();$('library').scrollIntoView({block:'start'});
  });
  $('saved').addEventListener('click',() => {onlySaved=!onlySaved;apply()});
  $('filter').addEventListener('click',() => {
    $('options').hidden = !$('options').hidden;
    $('filter').setAttribute('aria-expanded',String(!$('options').hidden));
  });
  $('reset').addEventListener('click',reset);
  $('empty').querySelector('button').addEventListener('click',reset);
  function themeTitle(){
    $('theme').title = root.dataset.theme==='dark'?'밝은 테마로 바꾸기':'어두운 테마로 바꾸기';
    $('theme').setAttribute('aria-label',$('theme').title);
  }
  $('theme').addEventListener('click',() => {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('theme',root.dataset.theme) } catch {}
    themeTitle();
  });
  themeTitle();
  for(const [index,[file,id,title,desc]] of clips.entries()) {
    const a = add($('clips'),'a','video');
    a.href = 'https://www.youtube.com/watch?v='+id;
    a.target='_blank'; a.rel='noopener';
    a.hidden = index>=3;
    const frame = add(a,'div','video-img');
    const image = add(frame,'img');
    image.loading='lazy'; image.alt=''; image.src = 'assets/clip-'+file+'.webp';
    add(a,'h3','',title);
    add(a,'p','',desc);
  }
  $('more').addEventListener('click',() => {
    const expand = $('more').getAttribute('aria-expanded')!=='true';
    $('more').setAttribute('aria-expanded',String(expand));
    $('more').textContent = expand ? '영상 접기' : '놀이 영상 더 보기';
    [...$('clips').children].slice(3).forEach(a => a.hidden=!expand);
    if(!expand) $('videos').scrollIntoView({block:'nearest'});
  });
  $('creditsButton').addEventListener('click',() => $('credits').showModal());
  const links = document.querySelectorAll('.nav-link');
  function section(){
    const video = $('videos').getBoundingClientRect().top < innerHeight*.48 || scrollY+innerHeight>=document.documentElement.scrollHeight-4;
    links[0].classList.toggle('current',!video);
    links[1].classList.toggle('current',video);
  }
  addEventListener('scroll',section,{passive:true});
  const start = new URLSearchParams(location.search).get('category');
  if(categories.some(c=>c.id===start)) category=start;
  const last = history.state?.library;
  if(last && performance.getEntriesByType('navigation')[0]?.type==='back_forward'){
    if(categories.some(c=>c.id===last.category)) category=last.category;
    onlySaved=last.onlySaved;
    $('q').value=last.term;
    last.tags.forEach(t=>tags.add(t));
    $('options').hidden=!last.expanded;
    $('filter').setAttribute('aria-expanded',String(last.expanded));
    $('cats').scrollLeft=last.scroll;
    requestAnimationFrame(()=>scrollTo({top:last.y,behavior:'instant'}));
  }
  section();
  apply();
})();
