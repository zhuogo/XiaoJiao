import { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { assetUrl } from './asset-url'
import './generator.css'

type Palette = { id?: string; name?: string; body: string; corner: string; ink: string; accent: string; scene: string | null; blush: string; fluid: string; panel: string }
type Design = { expression: string; decorations: string[]; palette: Palette }
type Item = { id: string; name: string; group?: string }
type Catalog = { expressions: Item[]; decorations: Item[]; palettes: Palette[]; default_state: Design }
async function api(path: string, state?: Design) {
  const response = await fetch((import.meta.env.VITE_API_BASE || '/api/') + path, state ? {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(state)} : undefined)
  if (!response.ok) throw Error('请求失败，请检查生成服务后重试。')
  return response
}
function App() {
  const [catalog,setCatalog]=useState<Catalog>(), [design,setDesign]=useState<Design>(), [tab,setTab]=useState('表情')
  const [preview,setPreview]=useState(''), [warnings,setWarnings]=useState<string[]>([]), [error,setError]=useState(''), [status,setStatus]=useState(''), [retry,setRetry]=useState(0)
  const [loading,setLoading]=useState(false),[busy,setBusy]=useState(false),[size,setSize]=useState(512),[view,setView]=useState('原图'),[history,setHistory]=useState<Design[]>([])
  const generation=useRef(0)
  useEffect(()=>{let active=true;setError(''); api('catalog').then(r=>r.json()).then((c:Catalog)=>{if(!active)return;setCatalog(c);setDesign(c.default_state)}).catch(()=>{if(active)setError('生成服务暂时无法连接。请重试，或先浏览素材库。')});return()=>{active=false}},[retry])
  useEffect(()=>{if(!design)return; const id=++generation.current;let url='';setLoading(true);setError('');Promise.all([api('compose',design).then(r=>r.blob()),api('validate',design).then(r=>r.json())]).then(([blob,result])=>{if(id!==generation.current)return;url=URL.createObjectURL(blob);setPreview(url);setWarnings(result.warnings)}).catch(e=>{if(id===generation.current){setError(e.message);setPreview('')}}).finally(()=>{if(id===generation.current)setLoading(false)});return()=>{generation.current++;if(url)URL.revokeObjectURL(url)}},[design])
  function change(next:Design){if(design)setHistory(h=>[...h.slice(-29),design]);setDesign(next);setStatus('')}
  function toggle(item:Item){if(!design||!catalog)return;const selected=design.decorations.includes(item.id);change({...design,decorations:selected?design.decorations.filter(id=>id!==item.id):[...design.decorations.filter(id=>catalog.decorations.find(d=>d.id===id)?.group!==item.group),item.id]})}
  async function random(){setBusy(true);setError('');try{const r=await fetch((import.meta.env.VITE_API_BASE || '/api/')+'random',{method:'POST'});if(!r.ok)throw Error();change(await r.json())}catch{setError('随机生成失败，请重试。')}finally{setBusy(false)}}
  function save(){try{localStorage.setItem('xiaojiao-design-v1',JSON.stringify(design));setStatus('方案已保存在当前浏览器')}catch{setError('浏览器无法保存方案，请先导出图片。')}}
  function restore(){try{const saved=JSON.parse(localStorage.getItem('xiaojiao-design-v1')||'null');if(!saved){setStatus('还没有保存的方案');return}if(!catalog?.expressions.some(e=>e.id===saved.expression)||!Array.isArray(saved.decorations)||!saved.palette)throw Error();change(saved);setStatus('已恢复保存的方案')}catch{setError('保存的方案无法读取，请重新创建。')}}
  async function download(format:string){if(!design)return;setBusy(true);try{const blob=await api(`export?format=${format}&size=${size}`,design).then(r=>r.blob());const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download=`xiaojiao-${size}.${format}`;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);setStatus(`${format.toUpperCase()} 已生成`)}catch(e){setError((e as Error).message)}finally{setBusy(false)}}
  return <><header className="gen-header"><a className="brand" href={assetUrl('/')}>小角 <span>VI 生成器</span></a><nav aria-label="主导航"><a aria-current="page" href={assetUrl('/generator.html')}>图标生成</a><a href={assetUrl('/#cases')}>设计案例</a><a href={assetUrl('/materials.html')}>素材库</a></nav></header><main><div className="heading"><div><h1>设计你的小角</h1><p>从表情开始，用配色和动作赋予它性格。</p></div><div className="actions"><button onClick={restore} disabled={!catalog}>恢复方案</button><button onClick={save} disabled={!design}>保存方案</button></div></div>
  {error&&<div className="error" role="alert">{error} <button onClick={()=>catalog&&design?setDesign({...design}):setRetry(r=>r+1)}>重试</button></div>}
  {!catalog||!design?<div className="waiting" role="status">{error?'暂时无法开始生成':'正在加载小角素材…'} <a href={assetUrl('/materials.html')}>浏览素材库 ↗</a></div>:<div className="workspace">
  <section className="picker"><h2>选择素材</h2><div className="tabs">{['表情','装饰','配色'].map(t=><button key={t} aria-pressed={tab===t} onClick={()=>setTab(t)}>{t}</button>)}</div><div className="choices">{tab==='配色'?catalog.palettes.map(p=><button key={p.id} aria-pressed={design.palette.id===p.id} onClick={()=>change({...design,palette:p})}><img src={assetUrl(`/assets/palette-${p.id}.svg`)} alt=""/>{p.name}</button>):(tab==='表情'?catalog.expressions:catalog.decorations).map(item=><button key={item.id} aria-pressed={tab==='表情'?design.expression===item.id:design.decorations.includes(item.id)} onClick={()=>tab==='表情'?change({...design,expression:item.id}):toggle(item)}><img src={assetUrl(`/assets/${item.id}.svg`)} alt=""/>{item.name}</button>)}</div></section>
  <section className="canvas"><div className="canvas-head"><h2>实时预览</h2><span>{loading?'正在生成…':'SVG 矢量图形'}</span></div><div className={'stage '+(view==='深色'?'dark':'')} aria-busy={loading}>{preview&&<img src={preview} alt="当前小角设计" style={view==='小尺寸'?{width:96}:undefined}/>}</div><div className="preview-tabs">{['原图','小尺寸','深色'].map(v=><button key={v} aria-pressed={view===v} onClick={()=>setView(v)}>{v}</button>)}</div><div className="canvas-actions"><button onClick={random} disabled={busy}>随机一个小角</button><button disabled={!history.length} onClick={()=>{setDesign(history[history.length-1]);setHistory(h=>h.slice(0,-1))}}>撤销</button><button onClick={()=>change(catalog.default_state)}>重置</button></div><p className="status" role="status">{status||'选择素材即刻更新预览。深色模式仅改变预览底色。'}</p></section>
  <aside className="settings"><h2>当前方案</h2><dl><dt>表情</dt><dd>{catalog.expressions.find(e=>e.id===design.expression)?.name}</dd><dt>配色</dt><dd>{design.palette.name||'自定义'}</dd></dl><h3>已选装饰</h3>{design.decorations.length?design.decorations.map(id=><button className="selected" key={id} onClick={()=>change({...design,decorations:design.decorations.filter(d=>d!==id)})}>{catalog.decorations.find(d=>d.id===id)?.name} <span>移除 ×</span></button>):<p>尚未添加装饰</p>}<label className="transparent"><input type="checkbox" checked={!design.palette.scene} onChange={e=>change({...design,palette:{...design.palette,scene:e.target.checked?null:catalog.palettes.find(p=>p.id===design.palette.id)?.scene||'#E9ECE8'}})}/>透明背景</label>
  {warnings.length>0&&<div className="warning" role="status"><h3>组合建议</h3>{warnings.map(w=><p key={w}>{w}</p>)}<p>可移除相关装饰后再导出。</p></div>}
  <div className="export"><h2>导出图标</h2><label>PNG 宽度<select value={size} onChange={e=>setSize(Number(e.target.value))}>{[240,512,1024].map(n=><option key={n} value={n}>{n} px</option>)}</select></label><button className="primary" disabled={busy||loading||!preview} onClick={()=>download('png')}>下载 PNG</button><button disabled={busy||loading||!preview} onClick={()=>download('svg')}>下载 SVG</button><p>保留小角原始比例。SVG 可无损缩放。</p></div></aside></div>}
  </main></>
}
createRoot(document.getElementById('root')!).render(<App/> )
