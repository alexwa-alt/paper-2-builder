#!/usr/bin/env bash
# Push the commit just made, on top of whatever other jobs saved in the meantime (PLAN-concurrency.md).
# Used by the extract and tagging workflows: they change files that teachers' jobs don't touch, so git can always
# put their commit on top. Retries with a random wait, because many staff jobs may be saving at the same time.
set -u
for i in $(seq 1 8); do
  if git pull --rebase --quiet && git push --quiet; then exit 0; fi
  git rebase --abort 2>/dev/null || true
  echo "Someone else saved first; trying again ($i/8)."
  sleep $((5 + RANDOM % (5 * i)))
done
echo "::error::Could not save the results: the repository kept changing. Run the workflow again."
exit 1
