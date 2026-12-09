import { useState } from 'react'

export default function Events({ events }) {
  const [filter, setFilter] = useState('all')

  let shown = events
  if (filter === 'failed') {
    shown = events.filter((e) => !e.success)
  }
  if (filter === 'success') {
    shown = events.filter((e) => e.success)
  }

  const rows = shown.slice(0, 50)

  return (
    <div>
      <div className="row">
        <select value={filter} onChange={(e) => setFilter(e.target.value)}>
          <option value="all">All</option>
          <option value="failed">Failed</option>
          <option value="success">Success</option>
        </select>
        <span className="muted">Showing {rows.length} of {shown.length}</span>
      </div>
      <table>
        <thead>
          <tr>
            <th>Time</th>
            <th>User</th>
            <th>Host</th>
            <th>IP</th>
            <th>Location</th>
            <th>Result</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((e) => (
            <tr key={e.id}>
              <td>{e.timestamp}</td>
              <td>{e.user_id}</td>
              <td>{e.host_id}</td>
              <td>{e.source_ip}</td>
              <td>{e.location}</td>
              <td>{e.success ? 'Success' : 'Failed'}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
