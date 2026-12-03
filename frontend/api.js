// CORTEX frontend API client
export async function getStatus() {
  const r = await fetch('/api/status');
  return r.json();
}
export async function listQuestions() {
  const r = await fetch('/api/questions');
  return r.json();
}
export async function startRun(payload) {
  const r = await fetch('/api/runs', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload) });
  return r.json();
}
