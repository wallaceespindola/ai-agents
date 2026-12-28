---
name: wtech-website-deploy
description: Deploy the W-Tech website (~/git/wtech-website, wtechitsolutions.com) to production on server-vps and verify it live - pre-flight git/CI/nginx drift checks, ./deploy.sh, version and new-URL checks, rollback. Use when asked to "deploy the site", "deploy wtech website", "deploy it" while working in wtech-website, "ship the site to production", or "is the new version live?".
---

# W-Tech Website Deploy

Repo: `~/git/wtech-website`. Target: SSH alias `server-vps`, `/srv/wtech-website`, one container
(`wtech-website-web-1`) on `127.0.0.1:3100` behind nginx. Pushing to `main` does **not** deploy.

**This is production: run it only when the user explicitly asked to deploy.** "Commit", "push" or "bump
version" is not a deploy request. "Is it live?" needs only step 3.

## 1. Pre-flight

```bash
cd ~/git/wtech-website && git fetch -q && git status -sb && git log -1 --oneline
gh run list --branch main --workflow CI --limit 2
```

- `deploy.py` rsyncs the **working tree**, not a commit: uncommitted files ship too. Tree must be clean and in
  sync with `origin/main`; otherwise tell the user and ask.
- CI failed on HEAD: stop. Still running: fine, `deploy.sh` runs lint, typecheck and tests, and the image build
  must pass before the container is replaced.
- Version not bumped since the last deploy: mention it (`version-bump` skill), don't bump unasked.
- Deploy overwrites both nginx vhosts, so check nobody edited them on the server:

```bash
for n in wtechitsolutions.conf wtech-ip-redirect.conf; do
  ssh -o BatchMode=yes server-vps "cat /etc/nginx/sites-available/$n" |
    diff - <(sed 's/{{SERVER_IP}}/82.180.155.136/g; s/{{APP_PORT}}/3100/g' deploy/nginx/$n) && echo "$n in sync"
done
```

A diff that isn't a pending repo change means the server was edited: stop, copy it into `deploy/nginx/`
(keep the placeholders), commit, then deploy.

## 2. Deploy

```bash
./deploy.sh > "${TMPDIR:-/tmp}/wtech-deploy.log" 2>&1; echo "exit $?"; tail -25 "${TMPDIR:-/tmp}/wtech-deploy.log"
```

Takes about 3.5 minutes: use a 600000 ms timeout or run it in the background. `python3 deploy.py --dry-run`
prints every remote command without running it. Never print `.env.be` (uploaded as the server's `.env`).

## 3. Verify live

```bash
B=https://wtechitsolutions.com
curl -s $B/ | grep -oE 'v(<!-- -->)?[0-9]+\.[0-9]+\.[0-9]+' | head -1; grep -m1 '"version"' package.json
for p in "" services/ contact/ sitemap.xml <new-slug>/; do curl -s -o /dev/null -w "%{http_code} /$p\n" $B/$p; done
ssh server-vps 'docker ps --filter name=wtech-website-web --format "{{.Names}} {{.Status}}"'
```

Footer version must equal `package.json`, every URL 200, container `healthy`. Check each new post's slug and
one of its images; for a removed URL check the 308 redirect. Don't submit the contact form (it stores a message
and sends an email).

Report: version, commit, URLs checked, anything not verified.

## Failures

- **`network.host` entitlement error**: buildx under `docker compose build`. `deploy.py` avoids it by running
  `docker build --network host` first and then `compose up` without `--build`; keep it that way.
- **"remove the old wtechitsolutions.com server blocks"**: another nginx file claims the domain. Show it to the
  user; don't delete it.
- **`nginx -t` failed**: previous vhosts were restored and nginx was not reloaded, but the new container is
  already running. Fix `deploy/nginx/` and redeploy.
- **Site doesn't answer**: `ssh server-vps 'docker logs --tail 50 wtech-website-web-1'`. Contact form errors
  usually mean the host MongoDB (`127.0.0.1:27017`) is down; the pages are static and keep working.

## Rollback

No previous image is kept (`docker image prune` runs on every deploy), so rolling back is a rebuild of an older
tag. Ask the user first, then:

```bash
git worktree add /tmp/wtech-rollback vX.Y.Z && (cd /tmp/wtech-rollback && python3 deploy.py)
git worktree remove /tmp/wtech-rollback
```

The worktree has no `.env.be`, so the server keeps its current `.env`. Verify as in step 3.
