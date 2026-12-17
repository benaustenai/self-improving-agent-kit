# Ready queue: approved jobs, in doing order
Every yes from the owner that leaves work owed becomes a row the same turn, with the date (YYYY-MM-DD) in its approved cell: the start names any row older than 3 days (`tools/queue_check.py stale`). Take the top row whenever an agent is running in the background; never end a turn on "waiting" while a row is ready.

| id | job | approved (owner's words, date) | blocked by | done when |
|---|---|---|---|---|
| j001 | <job> | <words, date> | none | <how you'll know it's done> |
