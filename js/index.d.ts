export interface Company { ticker: string; name: string; market: string }
/** One figure in a reply of `latest`. */
export interface Figure { value: number; unit: string; fy: number; fp: string; end: string; filed: string; form: string | null; basis: string }
/** One row in a reply of `history`: m the line, v the value, u the unit. */
export interface Row { m: string; v: number; u: string; fy: number; fp: string; end: string; filed: string; form: string | null; basis: string; mkt: string }
export interface Reply<T> {
  ticker: string;
  as_of: string;
  full_history: boolean;
  company: { ticker: string; market: string; name: string; [key: string]: unknown } | null;
  /** The source notice for each market. Keep it beside the figures you show. */
  attribution: Record<string, string>;
  licence: { name: string; url: string; notice: string };
  data: T;
}
export interface Options { lines?: string | string[]; asOf?: string }
export class TradingAgentDataError extends Error { status: number; code?: string }
export interface Client {
  find(name: string, options?: { market?: string }): Promise<Company[]>;
  latest(id: string, options?: Options): Promise<Reply<Record<string, Figure>>>;
  history(id: string, options?: Options & { from?: string }): Promise<Reply<Row[]>>;
}
export function client(options?: { apiKey?: string }): Client;
