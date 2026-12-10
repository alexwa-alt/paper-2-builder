"""The AI paper builder: reads questions as text, chooses and orders them, and checks a paper for give-aways and overlaps.

  fulltext.py  one uniform text record for any question (past paper, released AI-written, or reserved), from whichever
               file holds its text
  check.py     the checks code can do for certain (ids, marks, quotas) and a free scan for answers that appear later
  choose.py    the AI calls: choose and order from a shortlist, and review a finished paper
  build.py     put them together: choose, check, review, swap, review again, with a fallback
  run.py       the workflow's entry point (reads the website's encrypted request, saves an encrypted result)
"""
