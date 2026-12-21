# Topic 11 — Frontend & Full Stack with React

## Goal

Build a user-facing React + TypeScript application that communicates with a backend through explicit API contracts. A production frontend is more than components: it includes accessibility, state, validation, security, testing, and reliable loading/error behavior.

## React mental model

- A **component** renders UI from props and state.
- **Props** are inputs from a parent; **state** is data that changes over time.
- Rendering should be a pure description of the current UI state.
- Effects synchronize with external systems; they should not replace ordinary derived calculations.
- Lists need stable keys so React can track identity across updates.

```tsx
type Task = { id: string; title: string; done: boolean };

function TaskList({ tasks }: { tasks: Task[] }) {
  if (tasks.length === 0) return <p>No tasks yet.</p>;
  return (
    <ul>
      {tasks.map((task) => (
        <li key={task.id}>
          <span>{task.title}</span>
          <span>{task.done ? "Complete" : "Open"}</span>
        </li>
      ))}
    </ul>
  );
}
```

Use TypeScript types to make API shape assumptions explicit, but remember compile-time types do not validate untrusted JSON at runtime.

## State and data fetching

Separate:

- **Local UI state:** open dialog, selected tab, current form draft.
- **Server state:** tasks, profile, query results, loading/error/staleness.
- **URL state:** filters, pagination, shareable search query.

Avoid duplicating server state in several components. Use a small shared data-fetching helper or a server-state library when the application warrants it. Handle loading, empty, success, stale, and error states deliberately.

Example API contract:

```http
GET /api/tasks?status=open
Authorization: Bearer <session credential>
```

```json
{
  "items": [{"id":"t-17","title":"Review deployment","done":false}],
  "nextCursor": null
}
```

The backend remains authoritative for authorization and validation. Frontend hiding of a button is not access control.

## Forms and user feedback

For a task form:

1. Label each field and associate errors with it.
2. Validate required fields in the client for fast feedback.
3. Validate again on the server.
4. Disable duplicate submission while the request is pending.
5. Show a useful success state or a recoverable error.
6. Keep user input when a transient request fails.

Client validation improves usability; server validation protects data integrity.

## Accessibility and security

- Use semantic HTML before custom ARIA.
- Every interactive control must work with keyboard navigation.
- Provide visible focus, labels, accessible names, and appropriate color contrast.
- Do not put secrets or privileged credentials into a frontend bundle.
- Treat user-generated content as untrusted; use framework escaping and avoid unsafe HTML injection.
- Protect authenticated mutations against CSRF where cookie-based auth requires it.
- Do not trust client-supplied user IDs or role claims without server-side verification.

## Full-stack request path

```text
React form -> client validation -> HTTPS request
  -> backend authentication/authorization
  -> request schema validation
  -> application use case -> database transaction
  -> typed response/error -> accessible UI update
```

Define errors as part of the API contract, for example:

```json
{"error":{"code":"VALIDATION_ERROR","message":"Title is required","field":"title"}}
```

Never display raw stack traces to users.

## Testing React features

- Unit test pure formatting/validation functions.
- Component test visible behavior: loading, success, error, keyboard interaction.
- Integration test API data handling with a controlled mock server.
- End-to-end test the critical user journey in a real browser.

Test what a user can observe rather than component implementation details. Include at least one test for a failed API request and one accessibility-oriented interaction.

## Practice project

Build a task dashboard:

- List tasks with server-side filtering and cursor pagination.
- Add/edit/complete a task with loading and error states.
- Make filters URL-shareable.
- Add keyboard and screen-reader-friendly controls.
- Add React component tests and one browser end-to-end test.
- Connect to the Python API from [Topic 16](../16_python_engineering/README.md).

## Self-check

1. Why is frontend validation not an authorization boundary?
2. When should data belong in the URL rather than component state?
3. Why should an effect not be used for every derived value?
4. What makes an error state accessible and actionable?
5. Which test would catch a mismatch between the browser and the real API?
