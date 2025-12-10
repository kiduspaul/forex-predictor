import React, { useEffect, useState } from 'react'

function TradingViewChart({ symbol, interval }) {
  useEffect(() => {
    const existing = document.getElementById('tv-js')
    if (!existing) {
      const s = document.createElement('script')
      s.id = 'tv-js'
      s.src = 'https://s3.tradingview.com/tv.js'
      s.onload = () => {
        try {
          new window.TradingView.MediumWidget({
            container_id: 'tv_chart',
            symbols: [[symbol]],
            interval: interval,
            width: '100%',
            height: 400,
            locale: 'en'
          })
        } catch (e) {
          // TradingView library may disallow some embeds; this is a best-effort
          const el = document.getElementById('tv_chart')
          if (el) el.innerText = 'TradingView widget not available in this embed.'
        }
      }
      document.head.appendChild(s)
    } else {
      // update container if script already present (best-effort)
      const el = document.getElementById('tv_chart')
      if (el) el.innerText = ''
    }
  }, [symbol, interval])

  return <div id="tv_chart" style={{border: '1px solid #ddd'}}></div>
}

export default function App() {
  const [symbol, setSymbol] = useState('EURUSD')
  const [timeframe, setTimeframe] = useState('1h')
  const [prediction, setPrediction] = useState(null)
  const [host, setHost] = useState(window.location.hostname.includes('localhost') ? 'http://localhost:8000' : '')

  async function getPrediction() {
    try {
      const res = await fetch((host || '') + '/predict', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ symbol, timeframe })
      })
      const data = await res.json()
      setPrediction(data)
    } catch (err) {
      setPrediction({ error: 'Could not contact backend. Is it running?' })
    }
  }

  return (
    <div style={{maxWidth:1000, margin:'0 auto', padding:20, fontFamily:'Arial, sans-serif'}}>
      <h1>Forex Predictor</h1>
      <div style={{display:'flex', gap:10, marginBottom:10}}>
        <select value={symbol} onChange={e=>setSymbol(e.target.value)}>
          <option>EURUSD</option>
          <option>GBPUSD</option>
          <option>USDJPY</option>
          <option>AUDUSD</option>
        </select>
        <select value={timeframe} onChange={e=>setTimeframe(e.target.value)}>
          <option value='1m'>1m</option>
          <option value='5m'>5m</option>
          <option value='1h'>1h</option>
          <option value='4h'>4h</option>
          <option value='1d'>1d</option>
        </select>
        <button onClick={getPrediction}>Predict</button>
      </div>

      <TradingViewChart symbol={'FX:'+symbol} interval={timeframe} />

      <div style={{marginTop:20}}>
        {prediction ? (
          prediction.error ? <div style={{color:'red'}}>{prediction.error}</div> : (
            <div style={{padding:12, border:'1px solid #eee'}}>
              <h3>Signal</h3>
              <p><b>Side:</b> {prediction.side}</p>
              <p><b>Entry:</b> {prediction.entry}</p>
              <p><b>TP:</b> {prediction.tp}</p>
              <p><b>SL:</b> {prediction.sl}</p>
              <p><b>Confidence:</b> {prediction.confidence}</p>
              <small>{prediction.timestamp}</small>
            </div>
          )
        ) : <div>No prediction yet</div>}
      </div>
    </div>
  )
}
