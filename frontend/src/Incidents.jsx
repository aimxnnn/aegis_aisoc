import Badge from './Badge.jsx'

export default function Incidents({ incidents, analysis, policy }) {
  if (incidents.length === 0) {
    return <p className="empty">No incidents found.</p>
  }

  return (
    <div className="cards">
      {incidents.map((inc, i) => {
        const a = analysis[i]
        const p = policy.find((x) => x.user_id === inc.user_id)
        return (
          <div className="card" key={inc.user_id}>
            <div className="row">
              <h3>User {inc.user_id}</h3>
              <Badge text={inc.severity} />
            </div>
            <p className="title">{inc.title}</p>
            <p className="muted">{inc.description}</p>

            {a && (
              <div className="box">
                <p className="label">Analyst report</p>
                <p>{a.explanation}</p>
                <p><b>Recommendation:</b> {a.recommendation}</p>
                <p className="muted">Confidence: {Math.round(a.confidence * 100)}%</p>
              </div>
            )}

            {p && (
              <div className="box">
                <p className="label">Policy decision</p>
                <p>{p.decision}</p>
                <p className="muted">{p.reason}</p>
                <div className="row">
                  <button disabled={p.approved}>Approve</button>
                  <button className="ghost">Dismiss</button>
                </div>
              </div>
            )}
          </div>
        )
      })}
    </div>
  )
}
