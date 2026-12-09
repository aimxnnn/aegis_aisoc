
import Badge from './Badge.jsx'

export default function Anomalies({ anomalies }) {
  if (!anomalies || anomalies.length === 0) {
    return <p className="empty">No anomaly data found.</p>
  }

  const sorted = [...anomalies].sort(
    (a, b) => b.anomaly_score - a.anomaly_score
  )

  return (
    <div className="panel">
      <h3>Anomaly Detection</h3>
      <p className="muted">
        Users ranked according to their anomaly scores.
      </p>

      <table>
        <thead>
          <tr>
            <th>User</th>
            <th>Total Logins</th>
            <th>Failed %</th>
            <th>Unique IPs</th>
            <th>Locations</th>
            <th>Hosts</th>
            <th>Anomaly Score</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          {sorted.map((a, i) => (
            <tr key={a.user_id || i}>
              <td>{a.user_id}</td>
              <td>{a.total_logins}</td>
              <td>{Number(a.failed_login_percentage || 0).toFixed(1)}%</td>
              <td>{a.unique_ips}</td>
              <td>{a.unique_locations}</td>
              <td>{a.unique_hosts}</td>
              <td>{Number(a.anomaly_score || 0).toFixed(2)}</td>
              <td>
                <Badge text={a.is_anomaly ? 'High' : 'Normal'} />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
