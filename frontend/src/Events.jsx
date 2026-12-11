import { useState } from 'react'

export default function Events({ events }) {
  const [filter, setFilter] = useState('all')

  let shown = events || []

  if (filter === 'failed') {
    shown = shown.filter(e => !e.success)
  }

  if (filter === 'success') {
    shown = shown.filter(e => e.success)
  }

  const rows = shown.slice(0, 50)

  return (
    <div className="panel">
      <h3>Authentication Events</h3>

      <div className="row">
        <select
          value={filter}
          onChange={e => setFilter(e.target.value)}
        >
          <option value="all">All Events</option>
          <option value="success">Successful Logins</option>
          <option value="failed">Failed Logins</option>
        </select>

        <span className="muted">
          Showing {rows.length} of {shown.length} events
        </span>
      </div>

      {shown.length === 0 ? (
        <p className="empty">No events found.</p>
      ) : (
        <table>
          <thead>
            <tr>
              <th>Timestamp</th>
              <th>User</th>
              <th>Host</th>
              <th>Source IP</th>
              <th>Location</th>
              <th>Result</th>
            </tr>
          </thead>

          <tbody>
            {rows.map((e, i) => (
              <tr key={e.id || i}>
                <td>{e.timestamp}</td>
                <td>{e.user_id}</td>
                <td>{e.host_id}</td>
                <td>{e.source_ip}</td>
                <td>{e.location}</td>
                <td>
                  <span className={e.success ? 'green' : 'red'}>
                    {e.success ? 'Successful' : 'Failed'}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  )
}
