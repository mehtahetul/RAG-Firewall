# Questions

Questions to be able to answer about this project, added to as it grows.
Read the explanation, close it, then write "My answer" from memory.

## Setup

### 1. Why do we have both `.env` and `.env.example`?

**Explanation:** `.env` holds the real API key and stays on my laptop, because `.gitignore` tells Git to skip it. `.env.example` is committed. It shows anyone who clones the repo which settings they need, with the key left blank.

**My answer:**

### 2. Why is `firewall` a separate package from `rag`?

**Explanation:** The firewall should be able to protect any RAG pipeline, not only this one. Keeping it separate also lets us switch it on and off, which we need in order to measure attack success with and without it. For this to hold, `firewall` must never import from `rag`.

**My answer:**

### 3. What happens to `pytest` if `pythonpath = src` is deleted from `pytest.ini`?

**Explanation:** All four tests fail with `ModuleNotFoundError`. Python only finds packages in the folders on its search path. Our packages are inside `src`, and that line adds `src` to the path when pytest runs.

**My answer:**

### 4. You committed a secret by mistake. Why isn't deleting it in the next commit enough?

**Explanation:** Git keeps every commit, so the secret can still be read in the older one. If it was never pushed, rewrite the commit (`git commit --amend` if it is the latest one). If it was pushed, treat it as stolen: revoke the key and create a new one first, then clean the history. Cleaning alone is not enough, because someone may already have copied it.

**My answer:**
