export type User = { id: number; email: string; display_name: string };
export type Interest = { id: number; name: string };
export type Suggestion = {
  id: number; title: string; description: string; interests: string[]; shared_interests: string[];
};
export type EventShort = { id: number; title: string; start_at: string };
export type Group = { id: number; title: string; description: string; interests: string[]; events: EventShort[] };
export type Status = "registered" | "cancelled" | null;
export type EventDetails = EventShort & {
  description: string; location: string; group_title: string; organizer_name: string;
  capacity: number | null; registered_count: number; my_status: Status;
};
export type MyRegistration = { event: EventShort; status: Status };

const MESSAGES: Record<string, string> = {
  invalid_credentials: "We could not log you in. Check your email and password.",
  email_taken: "We could not create the account. Try logging in or check your details.",
  event_full: "This event is full.",
  event_started: "This event has already started, so registration is closed.",
};

export class ApiError extends Error {
  constructor(public status: number, message: string) {
    super(message);
  }
}

export async function api<T>(method: string, path: string, body?: unknown): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`/api${path}`, {
      method,
      headers: body ? { "Content-Type": "application/json" } : undefined,
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch {
    throw new ApiError(0, "We could not connect. Try again.");
  }
  if (response.status === 204) return undefined as T;
  const data = await response.json().catch(() => null);
  if (response.ok) return data;
  const fallback = response.status === 422
    ? "Check the form: a valid email and a password of at least 8 characters are required."
    : "Something went wrong. Try again.";
  throw new ApiError(response.status, MESSAGES[data?.detail] ?? fallback);
}
