import React,{useState,useEffect} from 'react'
import {createRoot} from 'react-dom/client'
import './style.css'

const examples=['Show Sales spending and travel policy','What is our leave allowance?','Travel spending by team']
function App(){
 const [q,setQ]=useState(examples[0]),[result,setResult]=useState(null)
 const [busy,setBusy]=useState(false),[mode,setMode]=useState('Connecting')
 useEffect(()=>{fetch('/mode').then(r=>r.json()).then(r=>setMode(r.mode)).catch(()=>setMode('Disconnected'))},[])
 async function ask(query){
   setBusy(true);setQ(query);setResult(null)
   try{
     const r=await fetch('/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({query})})
     if(!r.ok) throw Error()
     setResult(await r.json())
   }catch{setResult({route:'Unavailable',answer:'Check the API server and model configuration.'})}
   finally{setBusy(false)}
 }
 return <main>
 <header><strong>◈ Inexplora</strong><small>● {mode} · Synthetic data</small></header>
 <section><small>WORKSPACE / 01</small><h1>Ask your workspace.</h1>
 <p>Search policies and check all-time travel spend for Sales, Operations and Engineering.</p>
 <form onSubmit={e=>{e.preventDefault();ask(q)}}><input aria-label="Question" maxLength={1000} disabled={busy} value={q} onChange={e=>setQ(e.target.value)}/><button disabled={busy||!q.trim()}>{busy?'Searching…':'Ask ↗'}</button></form>
 {examples.map(x=><button className="chip" key={x} disabled={busy} onClick={()=>ask(x)}>{x}</button>)}</section>
 {result&&<article aria-live="polite"><small>ROUTER → {result.route}</small><p>{result.answer}</p>
 {result.rows?.map(r=><div key={r.team}>{r.team} · ₹{r.travel_inr.toLocaleString('en-IN')}<meter min="0" max={Math.max(...result.rows.map(x=>x.travel_inr))} value={r.travel_inr}/></div>)}
 {result.sources?.map((s,i)=><details key={s.source}><summary>[{i+1}] {s.source}</summary>{s.excerpt}</details>)}</article>}
 </main>
}
createRoot(document.getElementById('root')).render(<App/>)
