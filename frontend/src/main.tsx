import { StrictMode, useCallback, useEffect, useState, type FormEvent, type ReactNode } from "react";
import { createRoot } from "react-dom/client";
import { api, ApiError, type EventDetails, type Group, type Interest, type MyRegistration, type Suggestion, type User } from "./api";
import "./style.css";

type Screen =
  | { name: "interests" | "groups" | "mine" }
  | { name: "group" | "event"; id: number };
type Go = (screen: Screen) => void;

const formatTime = (iso: string) =>
  new Date(iso).toLocaleString("en-GB", { dateStyle: "full", timeStyle: "short", timeZone: "Asia/Almaty" }) + " (Astana time)";

/** Loads data and keeps loading, error and ready states apart. */
function useLoad<T>(path: string) {
  const [data, setData] = useState<T>();
  const [error, setError] = useState("");
  useEffect(() => {
    let active = true;
    setData(undefined);
    setError("");
    api<T>("GET", path).then((d) => active && setData(d), (e: Error) => active && setError(e.message));
    return () => { active = false; };
  }, [path]);
  return { data, error, setData };
}

function State({ error }: { error: string }) {
  return error ? <p role="alert" className="error">{error}</p> : <p role="status">Loading…</p>;
}

function AccountForm({ onLogin }: { onLogin: (user: User, isNew: boolean) => void }) {
  const [isNew, setIsNew] = useState(true);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setError("");
    const body = Object.fromEntries(new FormData(event.currentTarget));
    try {
      onLogin(await api<User>("POST", isNew ? "/auth/register" : "/auth/login", body), isNew);
    } catch (e) {
      setError((e as Error).message);
      setBusy(false);
    }
  }

  return (
    <form className="card narrow" onSubmit={submit}>
      <h1>{isNew ? "Create account" : "Log in"}</h1>
      {isNew && <label>Display name<input name="display_name" required maxLength={80} autoComplete="nickname" /></label>}
      <label>Email<input name="email" type="email" required autoComplete="email" /></label>
      <label>Password{isNew && " (at least 8 characters)"}
        <input name="password" type="password" required minLength={isNew ? 8 : undefined}
          autoComplete={isNew ? "new-password" : "current-password"} />
      </label>
      {error && <p role="alert" className="error">{error}</p>}
      <button disabled={busy}>{isNew ? "Create account" : "Log in"}</button>
      <button type="button" className="link" onClick={() => { setIsNew(!isNew); setError(""); }}>
        {isNew ? "I already have an account" : "Create a new account"}
      </button>
    </form>
  );
}

function Interests({ go }: { go: Go }) {
  const all = useLoad<Interest[]>("/interests");
  const mine = useLoad<Interest[]>("/me/interests");
  const [error, setError] = useState("");
  if (!all.data || !mine.data) return <State error={all.error || mine.error} />;
  const chosen = new Set(mine.data.map((i) => i.id));

  function toggle(interest: Interest) {
    mine.setData(chosen.has(interest.id) ? mine.data!.filter((i) => i.id !== interest.id) : [...mine.data!, interest]);
  }
  async function save() {
    try {
      await api("PUT", "/me/interests", { interest_ids: [...chosen] });
      go({ name: "groups" });
    } catch (e) {
      setError(`Your interests were not saved. ${(e as Error).message}`);
    }
  }

  return (
    <>
      <h1>Choose your interests</h1>
      <p>We use only these interests to suggest groups.</p>
      <fieldset className="chips">
        <legend className="hidden">Interests</legend>
        {all.data.map((i) => (
          <label key={i.id} className="chip">
            <input type="checkbox" checked={chosen.has(i.id)} onChange={() => toggle(i)} />{i.name}
          </label>
        ))}
      </fieldset>
      {error && <p role="alert" className="error">{error}</p>}
      <button onClick={save} disabled={chosen.size === 0}>Save and see groups</button>
    </>
  );
}

function Groups({ go }: { go: Go }) {
  const { data, error } = useLoad<{ items: Suggestion[] }>("/groups/suggested");
  const all = useLoad<Group[]>("/groups");
  const card = (g: Suggestion | Group, reason?: ReactNode) => (
    <li key={g.id} className="card">
      <h3>{g.title}</h3>
      <p>{g.description}</p>
      {reason}
      <button onClick={() => go({ name: "group", id: g.id })}>Open {g.title}</button>
    </li>
  );
  return (
    <>
      <h1>Groups</h1>
      <h2>Suggested for you</h2>
      {!data ? <State error={error} /> : data.items.length === 0
        ? <p>No suggestions yet. <button className="link" onClick={() => go({ name: "interests" })}>Choose interests</button> or browse all groups.</p>
        : <ul>{data.items.map((g) => card(g, <p className="reason">Shared interests: {g.shared_interests.join(", ")}</p>))}</ul>}
      <h2>All groups</h2>
      {!all.data ? <State error={all.error} /> : all.data.length === 0
        ? <p>There are no groups yet.</p> : <ul>{all.data.map((g) => card(g))}</ul>}
    </>
  );
}

function GroupPage({ id, go }: { id: number; go: Go }) {
  const { data, error } = useLoad<Group>(`/groups/${id}`);
  if (!data) return <State error={error} />;
  return (
    <>
      <h1>{data.title}</h1>
      <p>{data.description}</p>
      <p>Interests: {data.interests.join(", ")}</p>
      <h2>Events</h2>
      {data.events.length === 0 && <p>This group has no events yet.</p>}
      <ul>
        {data.events.map((e) => (
          <li key={e.id} className="card">
            <h3>{e.title}</h3>
            <p>{formatTime(e.start_at)}</p>
            <button onClick={() => go({ name: "event", id: e.id })}>Open event</button>
          </li>
        ))}
      </ul>
    </>
  );
}

function EventPage({ id }: { id: number }) {
  const { data, error, setData } = useLoad<EventDetails>(`/events/${id}`);
  const [problem, setProblem] = useState("");
  const [busy, setBusy] = useState(false);
  if (!data) return <State error={error} />;
  const registered = data.my_status === "registered";

  async function change() {
    if (registered && !window.confirm("Cancel your registration?")) return;
    setBusy(true);
    setProblem("");
    try {
      setData(await api<EventDetails>(registered ? "DELETE" : "PUT", `/events/${id}/registration`));
    } catch (e) {
      setProblem((e as Error).message);
      // Show the real stored status instead of guessing it.
      await api<EventDetails>("GET", `/events/${id}`).then(setData, () => undefined);
    }
    setBusy(false);
  }

  return (
    <>
      <p className="reason">{data.group_title}</p>
      <h1>{data.title}</h1>
      <p>{data.description}</p>
      <dl className="card">
        <dt>When</dt><dd>{formatTime(data.start_at)}</dd>
        <dt>Where</dt><dd>{data.location}</dd>
        <dt>Organizer</dt><dd>{data.organizer_name}</dd>
        <dt>Registered</dt><dd>{data.registered_count}{data.capacity !== null && ` of ${data.capacity} places`}</dd>
      </dl>
      <div className="card">
        <h2 role="status">{registered ? "You are registered" : data.my_status === "cancelled" ? "Registration cancelled" : "Not registered"}</h2>
        {problem && <p role="alert" className="error">{problem}</p>}
        <button onClick={change} disabled={busy}>{registered ? "Cancel registration" : "Register for event"}</button>
      </div>
    </>
  );
}

function Mine({ go }: { go: Go }) {
  const { data, error } = useLoad<MyRegistration[]>("/me/registrations");
  if (!data) return <State error={error} />;
  return (
    <>
      <h1>My activities</h1>
      {data.length === 0 && <p>You have not registered for any event yet.</p>}
      <ul>
        {data.map(({ event, status }) => (
          <li key={event.id} className="card">
            <h3>{event.title}</h3>
            <p>{formatTime(event.start_at)}</p>
            <p className="reason">Status: {status}</p>
            <button onClick={() => go({ name: "event", id: event.id })}>Open event</button>
          </li>
        ))}
      </ul>
    </>
  );
}

function App() {
  const [user, setUser] = useState<User | null>();
  const [screen, setScreen] = useState<Screen>({ name: "groups" });
  const [error, setError] = useState("");
  const load = useCallback(() => {
    setError("");
    api<User>("GET", "/me").then(setUser, (e: ApiError) => (e.status === 401 ? setUser(null) : setError(e.message)));
  }, []);
  useEffect(load, [load]);

  async function logout() {
    try {
      await api("POST", "/auth/logout");
      setUser(null);
    } catch (e) {
      setError((e as Error).message);
    }
  }

  return (
    <>
      <header>
        <strong>CommonGround</strong>
        {user && (
          <nav aria-label="Main">
            <button className="link" onClick={() => setScreen({ name: "groups" })}>Groups</button>
            <button className="link" onClick={() => setScreen({ name: "interests" })}>Interests</button>
            <button className="link" onClick={() => setScreen({ name: "mine" })}>My activities</button>
            <button className="link" onClick={logout}>Log out</button>
          </nav>
        )}
      </header>
      <main>
        {error && <p role="alert" className="error">{error} <button className="link" onClick={load}>Reload</button></p>}
        {user === undefined && !error && <p role="status">Loading…</p>}
        {user === null && (
          <AccountForm onLogin={(u, isNew) => { setUser(u); setScreen({ name: isNew ? "interests" : "groups" }); }} />
        )}
        {user && screen.name === "interests" && <Interests go={setScreen} />}
        {user && screen.name === "groups" && <Groups go={setScreen} />}
        {user && screen.name === "mine" && <Mine go={setScreen} />}
        {user && screen.name === "group" && <GroupPage id={screen.id} go={setScreen} />}
        {user && screen.name === "event" && <EventPage id={screen.id} />}
      </main>
    </>
  );
}

createRoot(document.getElementById("root")!).render(<StrictMode><App /></StrictMode>);
