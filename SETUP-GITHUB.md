# Finish the GitHub Pages setup

Everything local is done: the repo is initialised, committed on `main`, and an SSH key
has been generated. Four steps left, all in the browser. Should take five minutes.

---

## 1. Add the SSH key to GitHub

This lets your Mac push without passwords. The **private** key stays on your machine and
is never shared; only the public half below goes to GitHub.

Copy this line:

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGhsweT5oUnDN9b39OlIz7+SDI72T/2SjAcx8rCG1IlM contact@morganbeats.com
```

Then go to **github.com → Settings → SSH and GPG keys → New SSH key**
Title: `Morgan Mac` · Key type: `Authentication Key` · paste · **Add SSH key**

*(No GitHub account? Create one first at github.com/signup. A free account is enough —
GitHub Pages is free on public repos.)*

---

## 2. Create an empty repository

**github.com/new**

- Name: `morgan-legal`
- **Public** (required for free Pages)
- **Do NOT** tick "Add a README", ".gitignore", or a licence. It must be empty or the push
  will be rejected.
- **Create repository**

---

## 3. Tell me your GitHub username

Say the word and I will run the push for you. Or run it yourself, replacing `USERNAME`:

```sh
cd ~/Documents/Claude/morgan-legal
git remote add origin git@github.com:USERNAME/morgan-legal.git
git push -u origin main
```

First push will ask you to trust `github.com` — type `yes`.

---

## 4. Turn on Pages and point the domain

**Repo → Settings → Pages**

- Source: **Deploy from a branch**
- Branch: `main` · folder: `/ (root)` · **Save**
- Custom domain: `legal.morganbeats.com` · **Save**
- Tick **Enforce HTTPS** once it becomes available (can take a few minutes)

Then at whatever hosts your DNS for morganbeats.com, add:

| Type | Name | Value |
|---|---|---|
| CNAME | `legal` | `USERNAME.github.io` |

DNS usually takes 10–30 minutes. GitHub will show a green tick on the Pages settings page
when the domain verifies, and issues the HTTPS certificate automatically.

---

## When it is live

- Current policy: **https://legal.morganbeats.com**
- Permanent v1.0 address: **https://legal.morganbeats.com/privacy/v1.0/**

Use the versioned address anywhere a document cites the policy, so the citation keeps
pointing at the exact text that was in force.

---

## Then update these to point at it

1. **beehiiv subscribe form** — `form_privacy_policy_url` currently points at the beehiiv
   post. Repoint it at `https://legal.morganbeats.com/privacy/v1.0/`.
2. **morganbeats.com footer** — it links `morganbeats.com/privacy-policy`, which still
   serves the old BeatStars-generated policy from 8 July 2024. **That one contradicts the
   new policy on advertising trackers.** Replace or repoint it in BeatStars Studio; do not
   leave two live policies making opposite claims.

---

## The one rule for later

Publishing v1.1 means **adding** `privacy/v1.1/`, repointing `index.html`, and leaving
`privacy/v1.0/` online and untouched forever. Privacy Policy §13 and Membership Terms
§15.10 both promise every version stays available unaltered at its own address.
