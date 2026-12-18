(() => {
  const find = selector => document.querySelector(selector);
  const menu = find('#attachments');
  const button = menu.querySelector('summary');
  function closeFiles(){
    menu.open = false;
    button.focus({preventScroll:true});
  }
  document.addEventListener('click', event => {
    if (menu.open && !menu.contains(event.target) && !event.target.closest('#get-files')) menu.open=false;
  });
  document.addEventListener('keydown',event=>{
    if(event.key==='Escape' && menu.open) closeFiles();
  });
  menu.addEventListener('focusout', event => {
    if (event.relatedTarget && !menu.contains(event.relatedTarget)) menu.open=false;
  });
  find('#get-files').addEventListener('click',()=>{
    menu.open=true;
    button.focus({preventScroll:true});
  });
  find('#dismiss').addEventListener('click',closeFiles);
  for (const a of document.querySelectorAll('a[href^="#"]')) {
    a.addEventListener('click', e => {
      if(e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      const dest = find(a.hash);
      dest.tabIndex=-1;
      dest.focus({preventScroll:true});
      dest.scrollIntoView();
    });
  }

  const viewer = find('#viewer');
  for(const trigger of document.querySelectorAll('[data-photo]')){
    trigger.addEventListener('click',()=>{
      const image = viewer.querySelector('img');
      image.src = trigger.dataset.photo;
      image.alt = trigger.dataset.caption;
      find('#caption').textContent=image.alt;
      viewer.showModal();
    });
  }
  viewer.addEventListener('click',event=>{
    if(event.target===viewer) viewer.close();
  });
  const notice=find('#notice');
  let timer;
  function report(message) {
    clearTimeout(timer); notice.textContent=message; notice.hidden=false;
    timer=setTimeout(()=>notice.hidden=true,3200);
  }
  for(const b of document.querySelectorAll('[data-copy]')) {
    b.addEventListener('click',async()=>{
      try {
        const snippet = document.getElementById(b.dataset.copy).textContent;
        if(!snippet.trim()) throw Error();
        try {await navigator.clipboard.writeText(snippet)}
        catch {
          const area=document.createElement('textarea');
          area.value=snippet;
          area.style.cssText='position:fixed;top:0;left:0;opacity:0';
          b.parentElement.append(area);
          area.select();
          const ok=document.execCommand('copy');
          area.remove();b.focus({preventScroll:true});
          if(!ok)throw Error();
        }
        report('코드를 복사했어요. MakeCode의 Python 편집기에 붙여 넣으세요.');
      } catch {
        report('복사가 차단됐어요. 첨부파일에서 코드를 내려받아 주세요.');
      }
    });
  }
  const back=find('.backlink');
  if(document.referrer && history.length>1){
    const prior=new URL(document.referrer);
    if(prior.origin===location.origin && ['/', '/index.html'].includes(prior.pathname)){
      back.addEventListener('click',e=>{
        if(!e.metaKey && !e.ctrlKey && !e.shiftKey && e.button===0){
          e.preventDefault(); history.back();
        }
      });
    }
  }
})();
