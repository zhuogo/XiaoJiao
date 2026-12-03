import { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { assetUrl } from './asset-url'
import './materials.css'

type Asset = { id: string; name: string; group: string; svg: string; png?: string; preview?: string; bundle?: string }
type Review = Record<string, { flagged: boolean; note: string }>
const groups = ['全部', '表情', '装饰', '配色', '基准', '历史', '展板', '产品图标']
function App() {
  const [assets, setAssets] = useState<Asset[]>([]), [error, setError] = useState(false), [reload, setReload] = useState(0)
  const [group, setGroup] = useState(() => location.hash === '#product-icons' ? '产品图标' : '表情'), [query, setQuery] = useState(''), [onlyFlagged, setOnlyFlagged] = useState(false)
  const [background, setBackground] = useState('gray'), [selected, setSelected] = useState<string[]>([]), [detail, setDetail] = useState<Asset | null>(null)
  const [review, setReview] = useState<Review>(() => { try { const v = JSON.parse(localStorage.getItem('xiaojiao-review-v1') || '{}'); return v && typeof v === 'object' && !Array.isArray(v) ? v : {} } catch { return {} } })
  const [storageError, setStorageError] = useState(false)
  const dialog = useRef<HTMLDialogElement>(null)
  useEffect(() => { const c = new AbortController(); setError(false); fetch(assetUrl('/assets/catalog.json'), {signal:c.signal}).then(r => { if (!r.ok) throw Error(); return r.json() }).then(setAssets).catch(e => { if (e.name !== 'AbortError') setError(true) }); return () => c.abort() }, [reload])
  useEffect(() => { try { localStorage.setItem('xiaojiao-review-v1', JSON.stringify(review)); setStorageError(false) } catch { setStorageError(true) } }, [review])
  useEffect(() => { if (!detail) return; const trigger = document.activeElement as HTMLElement; dialog.current?.showModal(); return () => { dialog.current?.close(); trigger?.focus() } }, [detail])
  const filtered = assets.filter(a => (group === '全部' || a.group === group) && (!onlyFlagged || review[a.id]?.flagged) && (a.name + a.svg).toLowerCase().includes(query.toLowerCase()))
  const compare = assets.filter(a => selected.includes(a.id))
  function update(id: string, patch: Partial<Review[string]>) { setReview(r => ({ ...r, [id]: { ...(r[id] || { flagged: false, note: '' }), ...patch } })) }
  function exportNotes() { const rows = assets.filter(a => review[a.id]?.flagged || review[a.id]?.note).map(a => ({ name: a.name, group: a.group, source: a.svg, ...review[a.id] })); const url = URL.createObjectURL(new Blob([JSON.stringify(rows, null, 2)], {type:'application/json'})); const a = document.createElement('a'); a.href = url; a.download = 'xiaojiao-review.json'; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000) }
  function picture(a: Asset) { return <img src={assetUrl(a.preview || a.svg)} alt={a.name} loading="lazy"/> }
  return <div className="review-app">
    <aside className="sidebar"><a className="brand" href={assetUrl('/')}><img src={assetUrl('/assets/expr-01-standard.svg')} alt=""/>小角<span>素材工作台</span></a><nav aria-label="素材分类">{groups.map(g => <button key={g} aria-pressed={group === g} onClick={() => { setGroup(g); setQuery('') }}><span>{g}</span><span>{g === '全部' ? assets.length : assets.filter(a => a.group === g).length}</span></button>)}</nav><div className="sidebar-note">熟悉的双眼，标志性的切角。<br/>从单个素材开始，重新看小角。</div><a href={assetUrl('/')}>返回品牌展厅 ↗</a></aside>
    <main><a href={assetUrl('/generator.html')} style={{display:'inline-block',marginBottom:16}}>图标生成 ↗</a><header className="title-row"><div><h1>小角素材检视</h1><p>表情、装饰与配色，逐个看清，再决定怎么改。</p></div><button className="primary" onClick={exportNotes}>导出调整清单</button></header>
      <div className="toolbar"><label className="search">搜索素材<input type="search" placeholder="名称或文件名" value={query} onChange={e => setQuery(e.target.value)}/></label><label>预览底色<select value={background} onChange={e => setBackground(e.target.value)}><option value="gray">浅灰</option><option value="white">纯白</option><option value="dark">深灰</option></select></label><label className="check"><input type="checkbox" checked={onlyFlagged} onChange={e => setOnlyFlagged(e.target.checked)}/>仅看待调整</label></div>
      {storageError && <p role="alert">浏览器无法保存标记，请导出调整清单以免丢失。</p>}
      {compare.length > 0 && <section className="comparison"><div className="section-title"><h2>并排对比 · {compare.length} / 3</h2><button onClick={() => setSelected([])}>清空对比</button></div><div className="compare-grid">{compare.map(a => <div key={a.id}><button className={'art '+background} onClick={() => setDetail(a)}>{picture(a)}</button><div className="caption"><span>{a.name}</span><button onClick={() => setSelected(s => s.filter(id => id !== a.id))}>移除</button></div></div>)}</div></section>}
      <section><div className="section-title"><h2>{group} <span>{filtered.length} 份素材</span></h2><span>点击图片放大 · 最多对比 3 份</span></div>
      {error ? <div className="empty" role="alert">素材加载失败。<button onClick={() => setReload(n => n+1)}>重新加载</button></div> : !assets.length ? <p role="status">正在加载素材…</p> : !filtered.length ? <div className="empty">没有符合条件的素材。<button onClick={() => {setQuery(''); setOnlyFlagged(false); setGroup('全部')}}>查看全部素材</button></div> : <div className="material-grid">{filtered.map(a => <article key={a.id}>
        <button className={'art '+background} onClick={() => setDetail(a)} aria-label={'放大 '+a.name}>{picture(a)}</button>
        <div className="material-info"><div className="caption"><h3>{a.name}</h3><span>{a.group}</span></div><p className="filename" title={a.svg}>{a.svg.split('/').pop()}</p><div className="card-actions"><button aria-pressed={!!review[a.id]?.flagged} onClick={() => update(a.id, { flagged: !review[a.id]?.flagged })}>{review[a.id]?.flagged ? '已标记待调整' : '标记待调整'}</button><button disabled={!selected.includes(a.id) && selected.length >= 3} aria-pressed={selected.includes(a.id)} onClick={() => setSelected(s => s.includes(a.id) ? s.filter(id => id !== a.id) : [...s,a.id])}>{selected.includes(a.id) ? '取消对比' : '加入对比'}</button></div></div>
      </article>)}</div>}</section><p className="footnote">标记与备注保存在当前浏览器。素材保留原貌；内置背景不会随预览底色改变。</p>
    </main>
    <dialog ref={dialog} onCancel={() => setDetail(null)} onClick={e => { if (e.target === e.currentTarget) setDetail(null) }} aria-labelledby="detail-name">{detail && <><div className="dialog-head"><h2 id="detail-name">{detail.name}</h2><button onClick={() => setDetail(null)} autoFocus>关闭 ×</button></div><div className={'detail-art '+background}>{picture(detail)}</div><p className="filename">{detail.svg}</p><label className="note-label">调整备注<textarea placeholder="例如：眼睛比例太大、装饰遮挡、配色不协调…" value={review[detail.id]?.note || ''} onChange={e => update(detail.id, {note:e.target.value})}/></label><div className="dialog-actions"><button aria-pressed={!!review[detail.id]?.flagged} onClick={() => update(detail.id, {flagged:!review[detail.id]?.flagged})}>{review[detail.id]?.flagged ? '已标记待调整' : '标记待调整'}</button><a href={assetUrl(detail.svg)} target="_blank" rel="noreferrer">打开原图 ↗</a><a href={assetUrl(detail.svg)} download>下载源文件 ↓</a>{detail.group === '产品图标' && detail.bundle && <a href={assetUrl(detail.bundle)} download>下载桌面图标包 ↓</a>}</div></>}</dialog>
  </div>
}
createRoot(document.getElementById('root')!).render(<App/> )
