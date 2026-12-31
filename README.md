# Take-me-with-AI

Review product feedback locally. See the [local implementation guide](local-app/README.md).

## How it works

Review product feedback locally. The local implementation supports flag reviews containing safety-related terms.

### Functional flow

```mermaid
flowchart TD
  I["Review strings"] --> P["Keyword screening"]
  P --> O["Flagged reviews and terms"]
```

### Technical architecture

```mermaid
flowchart TD
  U["Review input"] --> T["Tokenize review"]
  T --> K["Match safety terms"]
  K --> F["Flag text and matched terms"]
  F --> H["Human verification"]
```

| Component | Responsibility |
| --- | --- |
| Browser or CLI | Accept input and show results |
| Review analyzer | Process the input |
| Local JSON input | Supply data or provide local storage |
| No automatic reporting | Runtime boundary or constraint |

## Quick start

From local-app, run

```sh
python3 ui.py
# CLI: reviews.json contains an array of strings
python3 app.py reviews.json
```

Open http://127.0.0.1:7860 in your browser.

## Verification

Run `python3 test_app.py` from `local-app`.

## Limitations

Flags are preliminary and can miss context, negation and synonyms. Verify claims before acting.

## Original project notes

# Take-me-with-AI

A keyless local implementation is available in [local-app](local-app/README.md).

Run `cd local-app && python3 ui.py`, then open http://127.0.0.1:7860.

See the local guide for tests and limitations.
