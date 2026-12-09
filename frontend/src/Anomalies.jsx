import Badge from './Badge.jsx'

export default function Anomalies({ anomalies }) {
  if (anomalies.length === 0) {
    return <p className="empty">No data.</p>
  }

  const sorted = [...anomalies].sort((a, b) => b.anomaly_score - a.anomaly_score)

  return (
    <table>
      <thead>
        <tr>
          <th>User</th>
          <th>Logins</th>
          <th>Failed %</th>
          <th>IPs</th>
          <th>Locations</th>
          <th>Hosts</th>
          <th>Score</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        {sorted.map((a) => (
          <tr key={a.user_id}>
            <td>{a.user_id}</td>
            <td>{a.total_logins}</td>
            <td>{a.failed_login_percentage.toFixed(1)}</td>
            <td>{a.unique_ips}</td>
            <td>{a.unique_locations}</td>
            <td>{a.unique_hosts}</td>
            <td>{a.anomaly_score.toFixed(2)}</td>
            <td>
              {a.is_anomaly ? <Badge text="High" /> : <Badge text="Normal" />}
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
