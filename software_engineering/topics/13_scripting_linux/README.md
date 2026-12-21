# Topic 13 — Scripting and Linux

## Goal

Use the command line to inspect a system, automate repeatable work, and diagnose application behavior. Scripts should be predictable, bounded, and clear when they fail.

## Processes and exit codes

A process is a running program with an ID, environment, open files, and resource use. A command returns an exit code; conventionally `0` means success and nonzero means failure. Use this signal in scripts and CI rather than parsing a human-readable success message.

```bash
python -m pytest
status=$?
if [ "$status" -ne 0 ]; then
  echo "Tests failed" >&2
  exit "$status"
fi
```

In Bash, `set -euo pipefail` is often useful, but it has edge cases (for example, commands in conditionals and pipelines). Understand each script's failure behavior and quote variables to avoid word splitting.

## Files, permissions, and pipelines

- `pwd`, `ls`, `find`: inspect location and files.
- `head`, `tail`, `less`: inspect bounded sections of output.
- `grep`/`rg`: search text.
- `sort`, `uniq`, `cut`, `awk`: transform line-oriented data.
- `chmod`: adjust permissions; grant only required access.
- `curl`: inspect HTTP/API behavior; avoid putting secrets in shell history.

Example: count HTTP status codes from a local access log:

```bash
awk '{count[$9]++} END {for (code in count) print code, count[code]}' access.log
```

Pipes connect stdout of one process to stdin of another. A pipeline can hide an earlier command's failure unless pipeline status is handled (`pipefail` in Bash).

## Environment and configuration

An environment variable is process configuration, not a secure secret store. Avoid printing the whole environment in CI logs. Prefer a local ignored `.env` for development and a secret manager/workload identity for deployment.

```bash
APP_ENV=development LOG_LEVEL=debug python -m app
```

Keep configuration names documented and validate required settings at startup so the application fails clearly rather than running with unsafe defaults.

## Diagnose a service

Given a local API that is not responding:

1. Check whether the process is running and which port it listens on.
2. Read recent application logs and identify the first error.
3. Probe the health endpoint with `curl -i http://localhost:8000/health`.
4. Check whether the database/container is healthy and reachable.
5. Inspect environment/configuration without exposing secrets.
6. Reproduce one request and preserve its correlation/request ID.

Do not treat "the process exists" as equivalent to "the service is ready."

## Safe automation practices

- Quote paths and variables: `"$file"`.
- Use a temporary directory and clean only explicitly scoped temporary files.
- Validate arguments and reject empty/unexpected values.
- Make repeated runs safe where possible (idempotent).
- Send diagnostics to stderr and keep stdout machine-readable if another program consumes it.
- Avoid `sudo` unless needed; scripts requiring privileges must explain exactly what changes.
- Add `--dry-run` for scripts that mutate or delete data.

## Practice

Write a script that:

- accepts an API base URL,
- checks `/health` with a timeout,
- reports status and elapsed time,
- exits nonzero on request failure or unhealthy response,
- never prints authorization tokens,
- supports a dry-run or a safe local target.

Then write a log-inspection command that counts status codes and identifies the five slowest requests from a sample access log. Document the expected log format and any assumptions.

## Self-check

1. Why should a CI script use exit status rather than just print "failed"?
2. What can go wrong when a pipeline hides an earlier command's exit code?
3. Why is an environment variable not automatically a secret manager?
4. What makes a script safe to rerun?
5. Which logs and IDs help connect a shell probe to an application trace?
