const API_URL = '/api'

export async function get(path) {
  const response = await fetch(API_URL + path)

  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`)
  }

  return response.json()
}

export async function post(path) {
  const response = await fetch(API_URL + path, { method: 'POST' })

  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`)
  }

  return response.json()
}
