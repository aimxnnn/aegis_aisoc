import { useEffect, useState } from 'react'
import { get } from './api.js'
import Incidents from './Incidents.jsx'
import Alerts from './Alerts.jsx'
import Anomalies from './Anomalies.jsx'
import Events from './Events.jsx'

const tabs = ['Incidents', 'Alerts', 'Anomalies', 'Events']

export default function App() {
  const [tab, setTab] = useState('Incidents')
  const [online, setOnline] = useState(false)
  const [loading, setLoading] = useState(true)
  const [events, setEvents] = useState([])
  const [alerts, setAlerts] = useState([])
  const [anomalies, setAnomalies] = useState([])
  const [incidents, setIncidents] = useState([])
  const [analysis, setAnalysis] = useState([])
  const [policy, setPolicy] = useState([])

  function load() {
    setLoading(true)
    Promise.all([
      get('/health'),
      get('/events'),
      get('/alerts'),
      get('/anomalies'),
      get('/incidents'),
      get('/analysis'),
      get('/policy')
    ]).then((r) => {
      setOnline(r[0].status === 'running')
      setEvents(r[1])
      setAlerts(r[2])
      setAnomalies(r[3])
      setIncidents(r[4])
      setAnalysis(r[5])
      setPolicy(r[6])
      setLoading(false)
    })
  }

  useEffect(() => {
    load()
  }, [])

  const failed = events.filter((e) => !e.success).length
  const flagged = anomalies.filter((a) => a.is_anomaly).length

  return (
    <div className="page">
      <header>
        <div>
          <h1>Aegis</h1>
          <p className="muted">AI SOC dashboard</p>
        </div>
        <div className="row">
          <span className={online ? 'dot on' : 'dot off'}></span>
          <span>{online ? 'Backend online' : 'Backend offline'}</span>
          <button onClick={load}>Refresh</button>
        </div>
      </header>

      <div className="stats">
        <div className="stat"><p>{events.length}</p><span>Events</span></div>
        <div className="stat"><p>{failed}</p><span>Failed logins</span></div>
        <div className="stat"><p>{alerts.length}</p><span>Alerts</span></div>
        <div className="stat"><p>{incidents.length}</p><span>Incidents</span></div>
        <div className="stat"><p>{flagged}</p><span>Anomalous users</span></div>
      </div>

      <nav>
        {tabs.map((t) => (
          <button
            key={t}
            className={t === tab ? 'tab active' : 'tab'}
            onClick={() => setTab(t)}
          >
            {t}
          </button>
        ))}
      </nav>

      {loading && <p className="empty">Loading...</p>}

      {!loading && tab === 'Incidents' && (
        <Incidents incidents={incidents} analysis={analysis} policy={policy} />
      )}
      {!loading && tab === 'Alerts' && <Alerts alerts={alerts} />}
      {!loading && tab === 'Anomalies' && <Anomalies anomalies={anomalies} />}
      {!loading && tab === 'Events' && <Events events={events} />}
    </div>
  )
}
