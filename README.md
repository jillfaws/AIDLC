# AIDLC

Sandbox repository for the agent-assisted SDLC pipeline
(https://gitlab.aws.dev/kaidin/autonomous-coding-agent).

Add the `agent:start` label to an issue and the pipeline picks it up,
implements the change on a branch, and opens a pull request.

## Layout

- `src/textstats.py` - small text utility the agent can extend
- `.github/workflows/agent-start.yml` - label trigger
