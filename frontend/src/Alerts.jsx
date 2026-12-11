import Badge from './Badge.jsx'

function detail(a) {
  if (a.failed_attempts) {
    return a.failed_attempts + ' failed attempts from ' + a.source_ip
  }

  if (a.location) return a.description + ' (' + a.location + ')'
  if (a.hosts) return a.description + ' (' + a.hosts + ' hosts)'
  if (a.unique_ips) return a.description + ' (' + a.unique_ips + ' IP addresses)'

  return a.description || 'Suspicious activity detected'
}

export default function Alerts({ alerts }) {
  if (!alerts || alerts.length === 0) {
    return <p className="empty">No security alerts found.</p>
  }

  return (
    <div className="panel">
      <h3>Security Alerts</h3>

      <table>
        <thead>
          <tr>
            <th>User</th>
            <th>Alert Type</th>
            <th>Details</th>
            <th>Severity</th>
          </tr>
        </thead>

        <tbody>
          {alerts.map((a, i) => (
            <tr key={i}>
              <td>{a.user_id}</td>
              <td>{a.alert_type}</td>
              <td>{detail(a)}</td>
              <td><Badge text={a.severity} /></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
