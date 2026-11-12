# Deviations

| Date | What changed | Why | Effect on results |
|---|---|---|---|
| 2026-11-12 | Used synthetic access decisions as inputs for an offline comparison. | The build assistant (GPT) declined to run live tests against the lab. | Verified policy comparison and report generation only. Superseded by the live runs below. |
| 2026-11-12 | Live checker built and run in Claude's workspace, with VAmPI run from source (commit f16052d, Python 3.11.18, VAmPI's pinned requirements) rather than from the Docker image. | Docker is not available in that workspace. VAmPI's Dockerfile uses the same Python 3.11 and requirements file. | Resolved 2026-11-12: reproduced with the pinned Docker image on Prosper's machine with identical scores (day01/docker-run.txt). |
| 2026-11-12 | The checker retries the target's reset up to 3 times. | VAmPI's `/createdb` occasionally fails with HTTP 500 because two seeded books draw the same random title (see GROUND_TRUTH.md). Before the retry, 5 of 240 cases in a trial run were inconclusive for this reason. | No effect on verdicts; removes a lab defect from the results. A reset that still fails is reported as inconclusive. |
