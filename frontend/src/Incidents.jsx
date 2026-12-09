
import Badge from './Badge.jsx'

export default function Incidents({ incidents, analysis, policy }) {
  if (incidents.length === 0) {
    return <p className="empty">No incidents found.</p>
  }

  return (
    <div className="cards">
      {incidents.map((inc, i) => {
        const report = analysis.find(
          a => a.user_id === inc.user_id
        ) || analysis[i]

        const decision = policy.find(
          p => p.user_id === inc.user_id
        )

        return (
          <div className="card" key={inc.user_id || i}>
            <p className="eyebrow">SECURITY INCIDENT</p>

            <div className="row">
              <h3>User {inc.user_id}</h3>
              <Badge text={inc.severity} />
            </div>

            <p className="title">{inc.title}</p>
            <p className="muted">{inc.description}</p>

            {report && (
              <div className="box">
                <p className="label">AI Analyst Explanation</p>
                <p>{report.explanation}</p>

                <p className="label">Recommendation</p>
                <p>{report.recommendation}</p>

                {report.confidence !== undefined && (
                  <p className="muted">
                    Confidence: {(report.confidence * 100).toFixed(1)}%
                  </p>
                )}
              </div>
            )}

            {decision && (
              <div className="box">
                <p className="label">Policy Decision</p>
                <p>{decision.decision}</p>
                <p className="muted">{decision.reason}</p>
                <Badge text={decision.approved ? 'Approved' : 'Pending'} />
              </div>
            )}
          </div>
        )
      })}
    </div>
  )
}
