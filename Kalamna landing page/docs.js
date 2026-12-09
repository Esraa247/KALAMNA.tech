(function(){
  var copyBtn=document.getElementById('copyMd');
  if(copyBtn){copyBtn.addEventListener('click',function(){
    var parts=['# '+(document.querySelector('.article-title h1')||{}).textContent];
    var lead=document.querySelector('.lead'); if(lead)parts.push(lead.textContent);
    [].forEach.call(document.querySelectorAll('.article-h2'),function(h){parts.push('\n## '+h.textContent);});
    var md=parts.join('\n\n');
    if(navigator.clipboard)navigator.clipboard.writeText(md).catch(function(){});
    var n=copyBtn.querySelector('.lbl'); if(n){var o=n.textContent;n.textContent='Copied';setTimeout(function(){n.textContent=o;},1400);}
  });}
  [].forEach.call(document.querySelectorAll('.codeblock .copy'),function(b){
    b.addEventListener('click',function(){
      var code=b.closest('.codeblock').querySelector('code');
      if(code&&navigator.clipboard)navigator.clipboard.writeText(code.textContent).catch(function(){});
      var o=b.textContent;b.textContent='Copied';setTimeout(function(){b.textContent=o;},1400);
    });
  });
  var links=[].slice.call(document.querySelectorAll('.toc-links a'));
  var secs=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1));});
  links.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var el=document.getElementById(a.getAttribute('href').slice(1));if(el)window.scrollTo({top:el.getBoundingClientRect().top+window.scrollY-90,behavior:'smooth'});});});
  function onScroll(){var pos=window.scrollY+140,act=0;secs.forEach(function(s,i){if(s&&s.offsetTop<=pos)act=i;});links.forEach(function(a,i){a.classList.toggle('active',i===act);});}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();
})();