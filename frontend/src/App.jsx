import { useEffect, useState } from 'react'
import { get, post } from './api.js'
import Incidents from './Incidents.jsx'
import Alerts from './Alerts.jsx'
import Anomalies from './Anomalies.jsx'
import Events from './Events.jsx'

const tabs = [
  'Overview',
  'Incidents',
  'Alerts',
  'Anomalies',
  'Events',
  'AI Analysis',
  'Policy',
  'Response'
]

export default function App() {
  const [tab, setTab] = useState('Overview')
  const [online, setOnline] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [events, setEvents] = useState([])
  const [alerts, setAlerts] = useState([])
  const [anomalies, setAnomalies] = useState([])
  const [incidents, setIncidents] = useState([])
  const [analysis, setAnalysis] = useState([])
  const [policy, setPolicy] = useState([])
  const [responses, setResponses] = useState([])
  const [responseLoading, setResponseLoading] = useState(false)

  async function load() {
    setLoading(true)
    setError('')

    try {
      const results = await Promise.all([
        get('/health'),
        get('/events'),
        get('/alerts'),
        get('/anomalies'),
        get('/incidents'),
        get('/analysis'),
        get('/policy')
      ])

      setOnline(results[0].status === 'healthy')
      setEvents(results[1])
      setAlerts(results[2])
      setAnomalies(results[3])
      setIncidents(results[4])
      setAnalysis(results[5])
      setPolicy(results[6])
    } catch (err) {
      setOnline(false)
      setError(err.message)
    }

    setLoading(false)
  }

  useEffect(() => {
    load()
  }, [])

  async function runResponse() {
    const confirmed = window.confirm(
      'Run the simulated response? No real systems or accounts are changed.'
    )

    if (!confirmed) return

    setResponseLoading(true)

    try {
      const result = await post('/response')
      setResponses(result)
    } catch (err) {
      setError(err.message)
    }

    setResponseLoading(false)
  }

  const failed = events.filter(e => !e.success).length
  const flagged = anomalies.filter(a => a.is_anomaly).length

  return (
    <div className="page">

      <header>
        <div>
          <div className="brand">
            <span className="brand-icon">🛡️</span>
            <div>
              <h1>AEGIS</h1>
              <p className="muted">AI Security Operations Center</p>
            </div>
          </div>
        </div>

        <div className="header-actions">
          <span className={online ? 'status online' : 'status offline'}>
            {online ? '● Backend Online' : '● Backend Offline'}
          </span>

          <button onClick={load} disabled={loading}>
            {loading ? 'Loading...' : '↻ Refresh'}
          </button>
        </div>
      </header>

      {error && <div className="error">{error}</div>}

      <section className="welcome">
        <div>
          <p className="eyebrow">SECURITY MONITORING</p>
          <h2>Security Overview</h2>
          <p className="muted">
            Monitor authentication activity, anomalies and security incidents.
          </p>
        </div>
        <div className="live-label">LIVE MONITORING</div>
      </section>

      <section className="stats">
        <div className="stat">
          <span>Total Events</span>
          <p>{events.length}</p>
          <small>Authentication activity</small>
        </div>

        <div className="stat">
          <span>Failed Logins</span>
          <p>{failed}</p>
          <small>Unsuccessful attempts</small>
        </div>

        <div className="stat">
          <span>Security Alerts</span>
          <p>{alerts.length}</p>
          <small>Detected threats</small>
        </div>

        <div className="stat">
          <span>Incidents</span>
          <p>{incidents.length}</p>
          <small>Correlated alerts</small>
        </div>

        <div className="stat">
          <span>Anomalies</span>
          <p>{flagged}</p>
          <small>Flagged users</small>
        </div>
      </section>

      <nav>
        {tabs.map(item => (
          <button
            key={item}
            className={tab === item ? 'tab active' : 'tab'}
            onClick={() => setTab(item)}
          >
            {item}
          </button>
        ))}
      </nav>

      {loading && <p className="empty">Loading security data...</p>}

      {!loading && !error && (
        <>
          {tab === 'Overview' && (
            <div className="overview-grid">
              <div className="panel">
                <h3>Security Summary</h3>
                <div className="summary-row">
                  <span>Backend connection</span>
                  <b className={online ? 'green' : 'red'}>
                    {online ? 'Connected' : 'Disconnected'}
                  </b>
                </div>
                <div className="summary-row">
                  <span>Failed login attempts</span>
                  <b>{failed}</b>
                </div>
                <div className="summary-row">
                  <span>Detected anomalies</span>
                  <b>{flagged}</b>
                </div>
                <div className="summary-row">
                  <span>Current incidents</span>
                  <b>{incidents.length}</b>
                </div>
              </div>

              <div className="panel">
                <h3>Login Activity</h3>
                <div className="chart">
                  <div>
                    <span>Successful</span>
                    <div className="bar-bg">
                      <div
                        className="bar green-bar"
                        style={{
                          width: events.length
                            ? `${events.filter(e => e.success).length / events.length * 100}%`
                            : '0%'
                        }}
                      />
                    </div>
                  </div>

                  <div>
                    <span>Failed</span>
                    <div className="bar-bg">
                      <div
                        className="bar red-bar"
                        style={{
                          width: events.length
                            ? `${failed / events.length * 100}%`
                            : '0%'
                        }}
                      />
                    </div>
                  </div>
                </div>
              </div>

              <div className="panel full">
                <h3>Recent Security Alerts</h3>
                <Alerts alerts={alerts.slice(0, 5)} />
              </div>
            </div>
          )}

          {tab === 'Incidents' && (
            <Incidents
              incidents={incidents}
              analysis={analysis}
              policy={policy}
            />
          )}

          {tab === 'Alerts' && <Alerts alerts={alerts} />}

          {tab === 'Anomalies' && (
            <Anomalies anomalies={anomalies} />
          )}

          {tab === 'Events' && <Events events={events} />}

          {tab === 'AI Analysis' && (
            <div className="cards">
              {analysis.length === 0 ? (
                <p className="empty">No analysis reports found.</p>
              ) : (
                analysis.map((a, i) => (
                  <div className="card" key={i}>
                    <p className="eyebrow">AI ANALYST REPORT</p>
                    <h3>User {a.user_id || i + 1}</h3>
                    <p><b>Severity:</b> {a.severity || 'N/A'}</p>
                    <div className="box">
                      <p className="label">Explanation</p>
                      <p>{a.explanation}</p>
                    </div>
                    <div className="box">
                      <p className="label">Recommendation</p>
                      <p>{a.recommendation}</p>
                    </div>
                    {a.confidence !== undefined && (
                      <p className="muted">
                        Confidence: {(a.confidence * 100).toFixed(1)}%
                      </p>
                    )}
                  </div>
                ))
              )}
            </div>
          )}

          {tab === 'Policy' && (
            <div className="panel">
              <h3>Policy Decisions</h3>
              {policy.length === 0 ? (
                <p className="empty">No policy decisions available.</p>
              ) : (
                <table>
                  <thead>
                    <tr>
                      <th>User</th>
                      <th>Severity</th>
                      <th>Decision</th>
                      <th>Reason</th>
                    </tr>
                  </thead>
                  <tbody>
                    {policy.map((p, i) => (
                      <tr key={i}>
                        <td>{p.user_id}</td>
                        <td>{p.severity}</td>
                        <td>{p.decision}</td>
                        <td>{p.reason}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </div>
          )}

          {tab === 'Response' && (
            <div className="panel">
              <h3>Simulated Incident Response</h3>
              <p className="muted">
                Execute the response logic defined in the backend.
                Incidents that need approval wait for an analyst; approved ones run a simulated playbook.
              </p>

              <button
                onClick={runResponse}
                disabled={responseLoading}
              >
                {responseLoading
                  ? 'Running...'
                  : 'Run Simulated Response'}
              </button>

              {responses.length > 0 && (
                <div className="box">
                  <h3>Response Results</h3>
                  <pre>{JSON.stringify(responses, null, 2)}</pre>
                </div>
              )}
            </div>
          )}
        </>
      )}

      <footer>
        AEGIS AI SOC · Security Monitoring Dashboard
      </footer>

    </div>
  )
}
