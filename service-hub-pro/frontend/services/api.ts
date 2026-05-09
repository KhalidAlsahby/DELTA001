export async function getHealth(baseUrl: string) {
  const res = await fetch(`${baseUrl}/health`);
  if (!res.ok) throw new Error("API unavailable");
  return res.json();
}
