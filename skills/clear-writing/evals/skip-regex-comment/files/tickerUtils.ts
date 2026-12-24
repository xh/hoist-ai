export const TICKER_RE = /^[A-Z]{1,5}(\.[A-Z]{1,2})?$/;

export function isValidTicker(s: string): boolean {
    return TICKER_RE.test(s.trim().toUpperCase());
}
