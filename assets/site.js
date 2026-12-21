(function(){
  var ZAP='5547991367710';
  // Repasse no próprio domínio que entrega o lead ao CRM do consultório (crm-anderson.crase.cloud).
  // O token do CRM fica só no servidor, em crm-config.php. No github.io (homologação) não envia.
  var ENDPOINT=/drandersonjuliani\.com\.br$/.test(location.hostname)?'/api/lead-crm.php':'';
  function link(msg){return 'https://wa.me/'+ZAP+'?text='+encodeURIComponent(msg)}

  // todos os botões de agendar abrem o formulário
  var modal=document.getElementById('agendar'),origem='botao';
  document.querySelectorAll('[data-agendar]').forEach(function(a){
    a.addEventListener('click',function(e){
      if(!modal||!modal.showModal){return}
      var f=modal.querySelector('form');
      e.preventDefault();
      if(a.dataset.agendar)f.motivo.value=a.dataset.agendar;
      var c=a.closest('section,header,.barra');origem=a.dataset.origem?a.dataset.origem:!c?'botao':c.id||(c.matches('.barra')?'barra-celular':c.tagName==='HEADER'?'topo':c.className.split(' ').pop());
      modal.showModal();
      setTimeout(function(){f.nome.focus()},50);
    });
  });
  if(modal){modal.querySelector('.fechar').addEventListener('click',function(){modal.close()});
  modal.addEventListener('click',function(e){if(e.target===modal)modal.close()});}

  // menu
  var bt=document.getElementById('menu-bt'),menu=document.getElementById('menu');
  if(bt&&menu){bt.addEventListener('click',function(){var ab=menu.classList.toggle('aberto');bt.setAttribute('aria-expanded',ab)});
  menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){menu.classList.remove('aberto');bt.setAttribute('aria-expanded',false)})});}

  // abas
  var abas=[].slice.call(document.querySelectorAll('.aba'));
  function abrir(t){abas.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;var p=document.getElementById(x.getAttribute('aria-controls'));p.hidden=!on;if(on)p.classList.add('ok')})}
  abas.forEach(function(t,i){
    t.addEventListener('click',function(){abrir(t)});
    t.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;var n=abas[(i+d+abas.length)%abas.length];abrir(n);n.focus()});
  });

  // conteúdos do Instagram
  var reels=[
    ['DNY1OKJB9GK','Pressão alta não é só problema de sedentário','Hipertensão'],
    ['DWIBZ1wiR3z','Avaliação pré-participação antes de começar a treinar','Esporte'],
    ['DNgqm0Iy74V','Treinar demais faz mal?','Esporte'],
    ['DQWcclgkahG','Pode voltar a treinar depois de um infarto?','Infarto'],
    ['DUS_qPfgHyG','Posso parar de tomar a estatina?','Colesterol'],
    ['DP67dOqDIxg','Anabolizante altera o seu colesterol?','Esporte'],
    ['DX_xVnQR_UC','O que é coração de atleta?','Esporte'],
    ['DVyOP-QjP7B','A dieta que reduz infarto','Prevenção'],
    ['DaiAYcDR7VC','Café aumenta a pressão arterial?','Hipertensão'],
    ['DMGp5y0y4F5','Entenda o que é o VO₂','Esporte']
  ];
  var tr=document.getElementById('trilho');
  if(tr)tr.innerHTML=reels.map(function(r){return '<a class="reel" href="https://www.instagram.com/reel/'+r[0]+'/" target="_blank" rel="noopener"><div class="capa"><img src="'+(window.RAIZ||'')+'assets/reel-'+r[0]+'.webp" alt="" loading="lazy" width="420" height="746"><span class="play"><svg><use href="#i-play"/></svg></span></div><small>'+r[2]+'</small><b>'+r[1]+'</b></a>'}).join('');

  // formulário: envia os dados para o sistema e segue para o WhatsApp
  function mascara(v){
    var d=v.replace(/\D/g,'').replace(/^55(?=\d{10,11}$)/,'').slice(0,11);
    if(d.length<3)return d.length?'('+d:'';
    if(d.length<7)return '('+d.slice(0,2)+') '+d.slice(2);
    if(d.length<11)return '('+d.slice(0,2)+') '+d.slice(2,6)+'-'+d.slice(6);
    return '('+d.slice(0,2)+') '+d.slice(2,7)+'-'+d.slice(7);
  }
  // origem da campanha: UTMs e IDs de clique, guardados por 90 dias para não perder ao navegar
  var utm={};
  try{var g=JSON.parse(localStorage.getItem('aj_origem')||'null');if(g&&Date.now()-g.t<7776e6)utm=g.v}catch(_){}
  var novo={};
  new URLSearchParams(location.search).forEach(function(v,k){if(/^(utm_|gclid|gbraid|wbraid|fbclid|tema$)/.test(k))novo[k]=v.slice(0,200)});
  if(Object.keys(novo).length){utm=novo;try{localStorage.setItem('aj_origem',JSON.stringify({t:Date.now(),v:novo}))}catch(_){}}
  var dl=window.dataLayer=window.dataLayer||[];
  var tipoPagina=document.body.classList.contains('lp')?'lp':'site';

  document.querySelectorAll('.form-agendar').forEach(function(f){
    var erro=f.querySelector('.erro'),bt=f.querySelector('button[type=submit]');
    f.telefone.addEventListener('input',function(){f.telefone.value=mascara(f.telefone.value)});
    var iniciou=false;
    f.addEventListener('focusin',function(){if(iniciou)return;iniciou=true;dl.push({event:'lp_form_inicio',pagina_tipo:tipoPagina,form_origem:f.dataset.origem})});
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var nome=f.nome.value.trim(),tel=f.telefone.value.replace(/\D/g,''),motivo=f.motivo.value,msgErro='';
      if(nome.length<2)msgErro='Escreva seu nome.';
      else if(tel.length<10)msgErro='Confira o seu WhatsApp com DDD.';
      else if(!motivo)msgErro='Escolha o motivo da consulta.';
      if(msgErro){erro.textContent=msgErro;erro.hidden=false;return}
      erro.hidden=true;bt.disabled=true;

      var dados={nome:nome,telefone:'+55'+tel,motivo:motivo,
        origem:f.dataset.origem==='contato'?'formulario-contato':origem,
        pagina:location.href,pagina_tipo:tipoPagina,enviado_em:new Date().toISOString(),utm:utm,
        event_id:'aj-'+Date.now().toString(36)+'-'+Math.random().toString(36).slice(2,8)};
      // evento de conversão sem dados pessoais nem clínicos (o motivo não vai para o pixel)
      dl.push({event:'form_submit',event_id:dados.event_id,form_id:dados.origem,pagina_tipo:tipoPagina,page_path:location.pathname});
      dl.push({event:'generate_lead',event_id:dados.event_id,pagina_tipo:tipoPagina,form_origem:dados.origem});
      var zap=link('Olá! Acabei de preencher o formulário no site e quero agendar uma consulta.');
      var foi=false;function seguir(){if(foi)return;foi=true;location.href=zap}

      if(!ENDPOINT){setTimeout(seguir,400);return}
      // formato que o CRM espera em /api/webhooks/site
      var crm={idEnvio:dados.event_id,nome:nome,whatsapp:dados.telefone,interesse:motivo,pagina:location.href.slice(0,300),
        mensagem:'Origem: '+dados.origem+' · '+(tipoPagina==='lp'?'Landing page':'Site')+(utm.tema?' · Tema: '+utm.tema:'')+(utm.gbraid?' · gbraid: '+utm.gbraid:'')+(utm.wbraid?' · wbraid: '+utm.wbraid:''),
        utmSource:utm.utm_source,utmMedium:utm.utm_medium,utmCampaign:utm.utm_campaign,utmContent:utm.utm_content,utmTerm:utm.utm_term,
        gclid:utm.gclid,fbclid:utm.fbclid,site:f.site?f.site.value:''};
      fetch(ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(crm),keepalive:true})
        .catch(function(){}).then(seguir);
      setTimeout(seguir,4000);
    });
  });

  // revelar ao rolar
  var els=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('ok');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(el){io.observe(el)});
  } else els.forEach(function(el){el.classList.add('ok')});
})();
