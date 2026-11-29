# Architecture

Agent-side flow: intent → short registry lookup → category selection → calculator ID → lazy import → local calculation → validation/formatting → answer.

Only metadata should be loaded into the agent context. Calculator implementation stays on disk and is imported only for the selected function. Avoid spawning a model/subagent for numeric tasks. For cross-category requests, invoke the smallest necessary set and combine their outputs.

Recommended deployment: pinned Git tag/release; local cache; integrity hash verification; tests before upgrade; rollback to prior version; no auto-execution of untrusted branches.
