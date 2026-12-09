export default function Badge({ text }) {
  const cls = 'badge ' + String(text).toLowerCase()
  return <span className={cls}>{text}</span>
}
