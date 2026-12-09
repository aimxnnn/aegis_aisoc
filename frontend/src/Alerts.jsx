import Badge from './Badge.jsx'

function detail(a) {
  if (a.failed_attempts) {
    return a.failed_attempts + ' failed attempts from ' + a.source_ip
  }
  if (a.locations) {
    return a.locations + ' locations'
  }
  if (a.hosts) {
    return a.hosts + ' hosts'
  }
  if (a.unique_ips) {
    return a.unique_ips + ' IP addresses'
  }
  return ''
}

export default function Alerts({ alerts }) {
  if (alerts.length === 0) {
    return <p className="empty">No alerts found.</p>
  }

  return (
    <table>
      <thead>
        <tr>
          <th>User</th>
          <th>Type</th>
          <th>Detail</th>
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
  )
}
