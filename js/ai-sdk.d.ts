import type { Tool } from "ai";
import type { Company, Figure, Row } from "./index.js";

type Refusal = { error: string; message: string };
export function companyAccounts(options?: { apiKey?: string }): {
  findCompany: Tool<{ name: string; market?: string }, Company[] | Refusal>;
  latestAccounts: Tool<{ id: string }, { company?: string; figures: Record<string, Figure>; source: Record<string, string> } | Refusal>;
  accountsHistory: Tool<{ id: string; lines: string[]; asOf?: string }, { company?: string; rows: Row[]; source: Record<string, string> } | Refusal>;
};
