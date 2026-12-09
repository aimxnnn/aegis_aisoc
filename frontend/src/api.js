export function get(path) {
  return fetch('/api' + path).then((res) => {
    if (res.ok) {
      return res.json()
    }
    return []
  })
}
