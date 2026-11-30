# Flask + Redis Visit Counter

A visit counter built with Flask and Redis, running in Docker.

It started as the CoderCo Containers Challenge, and I extended it so it works more
like a real deployment:

- **Load balanced:** nginx spreads traffic across multiple copies of the app
- **Persistent:** the count survives restarts
- **Configurable:** settings come from environment variables, not hardcoded values

## How it fits together

```
browser → nginx → web (3 copies) → Redis → volume
```

- **nginx:** the only way in. It passes each request to one of the web copies.
- **web:** the Flask app, running as several copies.
- **Redis:** stores the visit count, shared by every copy.
- **Volume:** keeps Redis's data safe when containers are removed.

## Run it

```bash
git clone https://github.com/a-a-mohamed/devops-learning-repo.git
cd devops-learning-repo/docker/coderco-challenge
docker compose up --build --scale web=3
```

Then visit:

- http://localhost:5000 for the welcome page
- http://localhost:5000/count, and refresh to watch the count go up

Stop it with:

```bash
docker compose down
```

## Try it out

**Load balancing:** refresh `/count` a few times, then run:

```bash
docker compose logs web
```

You'll see the requests spread across `web-1`, `web-2` and `web-3`.

**Persistence:** bump the count, run `docker compose down`, then start it again.
The count picks up where it left off.

## How it works

- **Scaling:** only one container can use a given port on the host, so the web
  copies don't publish one. nginx does instead, and forwards requests to them.
- **Load balancing:** nginx sends requests to the `web` service name, which points
  to every running copy, so the requests get shared out.
- **Persistence:** Redis saves to `/data`, which is mounted to a named volume
  that lives outside the container.
- **Config:** the Redis host and port are read from environment variables, so the
  same image can run anywhere without changes.

## What I learned

- **Ports have to match.** A mismatch between the compose file and the app's port
  gave me "connection refused". The fix was comparing the logs with `docker compose ps`.
- **Rebuild after code changes.** `docker compose up` reuses old images, so I needed `--build`.
- **`localhost` isn't what you think in containers.** It means the container itself,
  so services reach each other by name instead.
- **Scaling needs a load balancer.** Multiple copies can't share one host port,
  so nginx sits in front.
