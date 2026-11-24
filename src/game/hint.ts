import type { PlayRound } from './engine';

const key = (day: string) => `invisibleBorders.hint.v1.${day}`;

export function readHint(day: string): string | null {
  try { return localStorage.getItem(key(day)); }
  catch { return null; }
}

export async function redeemDailyHint(day: string, roundId: string): Promise<string | null> {
  const reserve = () => {
    const existing = localStorage.getItem(key(day));
    if (existing) return existing;
    localStorage.setItem(key(day), roundId);
    return roundId;
  };
  try {
    return navigator.locks ? await navigator.locks.request(key(day), reserve) : reserve();
  } catch { return null; }
}

// Rule out half the nonmatches. A stable ordering keeps the clue identical on reload.
export function hintedCountries(round: PlayRound): Set<string> {
  const rank = (code: string) => {
    let value = 2166136261;
    for (const c of code + round.id) value = Math.imul(value ^ c.charCodeAt(0), 16777619);
    return value >>> 0;
  };
  const others = round.eligible.filter(code => !round.answers.includes(code)).sort((a,b) => rank(a)-rank(b));
  return new Set([...round.answers, ...others.slice(0, Math.ceil(others.length / 2))]);
}
