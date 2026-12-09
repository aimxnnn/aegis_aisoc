
export default function Badge({ text }) {
  const cls = 'badge ' + String(text || 'normal').toLowerCase()

  return (
    <span className={cls}>
      {text || 'Normal'}
    </span>
  )
}
