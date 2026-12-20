const languages=[["es", "Spanish", "¡Hola!", "¿Qué canción te gusta últimamente?", "What song are you into lately?"], ["en", "English", "Hello!", "What’s your favorite way to spend a Sunday?", "Tell your partner about your ideal Sunday."], ["ja", "Japanese", "こんにちは", "休みの日は何をしますか？", "What do you do on your days off?"], ["fr", "French", "Bonjour !", "Tu écoutes quoi en ce moment ?", "What are you listening to these days?"], ["ko", "Korean", "안녕하세요", "어떤 음식을 좋아해요?", "What food do you like?"], ["de", "German", "Hallo!", "Was machst du am Wochenende?", "What are you doing this weekend?"], ["bn", "Bengali", "হ্যালো!", "আপনার প্রিয় খাবার কী?", "What’s your favorite food?"], ["pt", "Portuguese", "Olá!", "Qual é o seu filme favorito?", "What’s your favorite movie?"], ["zh", "Chinese", "你好！", "你喜欢什么音乐？", "What music do you like?"], ["ru", "Russian", "Привет!", "Какая у тебя любимая книга?", "What’s your favorite book?"], ["ar", "Arabic", "مرحباً", "ما هي هوايتك المفضلة؟", "What’s your favorite hobby?"], ["hi", "Hindi", "नमस्ते!", "आपको कौन सा खाना पसंद है?", "What food do you like?"], ["tr", "Turkish", "Merhaba!", "En sevdiğin şehir hangisi?", "What’s your favorite city?"], ["id", "Indonesian", "Halo!", "Apa makanan favoritmu?", "What’s your favorite food?"], ["it", "Italian", "Ciao!", "Cosa fai nel tempo libero?", "What do you do in your free time?"], ["vi", "Vietnamese", "Xin chào!", "Bạn thích nghe nhạc gì?", "What music do you like listening to?"], ["th", "Thai", "สวัสดี", "คุณชอบกินอะไร", "What do you like to eat?"], ["pl", "Polish", "Cześć!", "Jaki jest twój ulubiony film?", "What’s your favorite movie?"], ["nl", "Dutch", "Hallo!", "Wat doe je graag in je vrije tijd?", "What do you like doing in your free time?"], ["uk", "Ukrainian", "Привіт!", "Яка твоя улюблена пісня?", "What’s your favorite song?"]];
document.documentElement.classList.add("js")
const $=s=>document.querySelector(s)
const menu=$('#menu'), nav=$('#nav')
function toggle(open){
 nav.classList.toggle('open',open)
 menu.setAttribute('aria-expanded',String(open))
}
menu.onclick=()=>toggle(!nav.classList.contains('open'))
document.addEventListener('click',e=>{if(!menu.contains(e.target))toggle(false)})
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){toggle(false);menu.focus()}})
if($('#mail')){
 const code=new URLSearchParams(location.search).get('lang')
 const choice=languages.find(l=>l[0]===code)
 if(choice){
  $('#chosen').hidden=false
  $('#chosen').textContent='Practice language: '+choice[1]
  $('#mail').href+='&body='+encodeURIComponent('Hello Lingzy,\n\nI’d like to join the Android beta and practice '+choice[1]+'.\nThank you!')
 }
}
if($('#locale')){
 const copy={
 es:'Cómo funciona|Idiomas|Seguridad|Preguntas|Unirme|Beta para Android|Habla con|el mundo.|Encuentra un compañero, intercambia notas de voz y conversa en directo en más de 48 idiomas.|Unirme a la beta|Probar una charla|¿Qué idioma quieres practicar?',
 bn:'কীভাবে কাজ করে|ভাষা|নিরাপত্তা|প্রশ্নোত্তর|যোগ দিন|অ্যান্ড্রয়েড বেটা|কথা বলুন|বিশ্বের সাথে।|ভাষা শেখার সঙ্গী খুঁজুন, ভয়েস নোট পাঠান আর ৪৮টিরও বেশি ভাষায় সরাসরি কথা বলুন।|বেটায় যোগ দিন|কথা শুরু করুন|কোন ভাষা চর্চা করতে চান?',
 ru:'Как начать|Языки|Безопасность|Вопросы|Участвовать|Бета для Android|Общайся|с миром.|Находи собеседников, отправляй голосовые сообщения и общайся на 48+ языках.|Участвовать в бете|Пример беседы|Какой язык хочешь практиковать?',
 zh:'使用方法|语言|安全|常见问题|加入测试|安卓版测试|与世界|对话。|寻找语伴，互发语音消息，用超过48种语言实时交流。|加入安卓测试|尝试对话|你想练习哪种语言？',
 ar:'طريقة الاستخدام|اللغات|الأمان|الأسئلة|انضم|نسخة أندرويد التجريبية|تحدث مع|العالم.|اعثر على شريك لغوي وتبادل الرسائل الصوتية وتحدث مباشرة بأكثر من 48 لغة.|انضم إلى النسخة التجريبية|جرّب محادثة|ما اللغة التي تريد ممارستها؟',
 ja:'使い方|言語|安全|よくある質問|参加する|Android ベータ版|世界と|話そう。|言語パートナーを見つけて、音声メッセージやライブ会話で48以上の言語を練習しましょう。|ベータ版に参加|会話を試す|何語を練習したいですか？'}
 const labels=[...document.querySelectorAll('[data-i]')]
 copy.en=labels.map(el=>el.textContent).join('|')
 $('#locale').onchange=({target:{value:c}})=>{
  $('#loc').textContent=c.toUpperCase()
  const words=copy[c].split('|')
  labels.forEach((el,i)=>{el.textContent=words[i];el.lang=c})
  document.querySelector('header').lang=c
  $('#intro').lang=c;$('#intro').dir=c==='ar'?'rtl':'ltr'
 }
 let current=languages[0]
 const dialog=$('dialog')
 function show(row){
  current=row
  const [code,name,greeting,phrase,meaning]=row
  $('#practice-page').href='/practice/'+code+'/'
  $('#selected').textContent=name
  $('#phrase').lang=code;$('#phrase').dir='auto'
  $('#phrase').textContent=greeting+' '+phrase
  $('#meaning').textContent=meaning
  document.querySelectorAll('a[href^="/download/"]').forEach(a=>a.href='/download/?lang='+code)
  $('#feedback').textContent=''
  const selectedButton=document.querySelector('.lang[data-code="'+code+'"]')
  document.querySelectorAll('.lang').forEach(button=>button.classList.toggle('selected',button===selectedButton))
  $('#copy').onclick=async()=>{
   try {
    await navigator.clipboard.writeText($('#phrase').textContent)
    $('#feedback').textContent='Phrase copied'
   } catch {
    const range=document.createRange()
    range.selectNodeContents($('#phrase'))
    window.getSelection().removeAllRanges()
    window.getSelection().addRange(range)
    $('#feedback').textContent='Phrase selected. Use Copy on your device.'
   }
  }
  if("speechSynthesis" in window){
   const synth=window.speechSynthesis
   const configure=()=>{
    const voice=synth.getVoices().find(v=>v.localService && v.lang.toLowerCase().split(/[-_]/)[0]===code)
    $("#listen").hidden=!voice
    $("#listen").onclick=()=>{
     synth.cancel()
     const speech=new SpeechSynthesisUtterance($("#phrase").textContent)
     speech.lang=voice.lang; speech.voice=voice; speech.rate=0.9
     synth.speak(speech)
    }
   }
   configure(); synth.onvoiceschanged=configure
   dialog.onclose=()=>{synth.cancel();synth.onvoiceschanged=null}
  }
  dialog.showModal()
 }
 document.querySelectorAll('.lang').forEach((el,i)=>el.onclick=()=>show(languages[i]))
 document.querySelectorAll('.person').forEach(el=>{
  el.disabled=false
  const code=el.querySelector('[lang]').lang
  el.onclick=()=>show(languages.find(row=>row[0]===code))
 })
 $('.demo').onclick=e=>{e.preventDefault();show(current)}
 $('#close').onclick=()=>dialog.close()
 dialog.onclick=e=>{if(e.target===dialog){
 const r=dialog.getBoundingClientRect()
 if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()
 }}
 $('#more').onclick=e=>{
 const open=$('.langs').classList.toggle('all')
 e.target.textContent=open?'Less −':'More +'
 e.target.setAttribute('aria-expanded',String(open))
 if(open)document.querySelectorAll('.lang')[7].focus()
 else $('#languages').scrollIntoView()
 }
 document.documentElement.classList.add('js')
}

// Use elapsed time, since mobile browsers can suspend intervals in background tabs.
if($('#timer')){
 const phases=[
  [120,'Agree on the format','Decide who speaks first and when to give feedback.'],
  [480,'Your turn','Describe a favorite meal in the language you’re learning.'],
  [840,'Switch languages','Ask your partner about a meal they love. Let them lead.'],
  [900,'Choose one phrase','Each of you can share one expression to remember.']
 ]
 let elapsed=0, started=null, interval
 const run=$('#run')
 const duration=()=>elapsed+(started===null ? 0 : Date.now()-started)
 function draw(){
  const seconds=Math.min(900,Math.floor(duration()/1000))
  const i=phases.findIndex(([end])=>seconds<end)
  const [end,title,hint]=phases[i]||[900,'Practice complete','Save your phrase and agree on a topic for next time.']
  if($('#turn').textContent!==title){
   $('#turn').textContent=title
   $('#phase').textContent=i<0?'Finished':(i+1)+' of 4'
   $('#hint').textContent=hint
  }
  const left=end-seconds
  $('#remaining').textContent=[Math.floor(left/60),left%60].map(n=>String(n).padStart(2,'0')).join(':')
  $('#timer progress').value=seconds
  if(i<0){clearInterval(interval);started=null;elapsed=900000;run.textContent='Restart'}
 }
 run.onclick=()=>{
  if(started===null){
   if(elapsed>=900000)elapsed=0
   started=Date.now()
   interval=setInterval(draw,500)
   run.textContent='Pause'
  }else{
   elapsed=duration()
   started=null
   clearInterval(interval)
   run.textContent='Resume'
  }
  draw()
 }
 $('#reset').onclick=()=>{
  clearInterval(interval)
  started=null
  elapsed=0
  run.textContent='Start'
  draw()
 }
 $('#timer').hidden=false
 document.addEventListener('visibilitychange',draw)
}

if ($('#faq-search')) {
 const answers=[...document.querySelectorAll('.answers details')]
 $('#faq-search').oninput=event=>{
  const words=event.target.value.toLowerCase().trim().split(/\s+/)
  let count=0
  for(const item of answers){
   item.hidden=!words.every(word=>item.textContent.toLowerCase().includes(word))
   if(!item.hidden)count++
  }
  $('#faq-results').textContent=count?count+' matching answers':'No match. Try a shorter phrase or contact support below.'
 }
}
if ($('#probe')) {
 $('#probe').onclick=async()=>{
  const button=$('#probe'),status=$('#checked')
  button.disabled=true
  status.textContent='Checking…'
  $('#checks').replaceChildren()
  const list=[['Homepage','/'],['Help center','/help/'],['Practice cards','/practice/'],['Android beta','/download/']]
  await Promise.all(list.map(async ([name,path])=>{
   const row=document.createElement('li'),state=document.createElement('strong')
   row.append(name,state);$('#checks').append(row)
   const ctl=new AbortController(),timer=setTimeout(()=>ctl.abort(),8000)
   try {
    const res=await fetch(path,{cache:'no-store',signal:ctl.signal,credentials:'omit'})
    const ok=res.ok && (await res.text()).includes('rel="canonical" href="https://lingzy.live'+path+'"')
    state.textContent=ok?'Reachable':'Check failed'
    state.className=ok?'healthy':'failed'
   } catch {state.textContent='Unreachable';state.className='failed'}
   finally {clearTimeout(timer)}
  }))
  status.textContent='Checked at '+new Date().toLocaleTimeString()
  button.disabled=false
  button.textContent='Check again'
 }
}
if ($('#deck')) {
 const cards=[...document.querySelectorAll('.study-card')], synth=window.speechSynthesis
 let index=0
 const current=()=>cards[index].querySelector('h2')
 const voice=()=>synth?.getVoices().find(v=>v.localService && v.lang.split(/[-_]/)[0]===current().lang)
 function showCard(next){
  synth?.cancel()
  index=next
  cards.forEach((card,i)=>{card.hidden=i!==index;card.querySelector('p').hidden=true})
  $('#prev-card').disabled=index===0
  $('#next-card').textContent=index===cards.length-1?'Restart':'Next'
  $('#reveal').textContent='Meaning'
  $('#reveal').setAttribute('aria-expanded','false')
  $('#hear').hidden=!voice()
 }
 $('#reveal').onclick=()=>{
  const meaning=cards[index].querySelector('p')
  meaning.hidden=!meaning.hidden
  $('#reveal').textContent=meaning.hidden?'Meaning':'Hide'
  $('#reveal').setAttribute('aria-expanded',String(!meaning.hidden))
 }
 $('#prev-card').onclick=()=>showCard(Math.max(0,index-1))
 $('#next-card').onclick=()=>showCard((index+1)%cards.length)
 $('#hear').onclick=()=>{
  if(!voice())return
  synth.cancel()
  const line=new SpeechSynthesisUtterance(current().textContent)
  line.voice=voice();line.lang=line.voice.lang;line.rate=.85
  synth.speak(line)
 }
 synth?.addEventListener('voiceschanged',()=>{$('#hear').hidden=!voice()})
 window.addEventListener('pagehide',()=>synth?.cancel())
 showCard(0)
 $('.study-tools').hidden=false
}
