# Summarize product reviews with evidence and safety flags

Python 3.12, standard library only. No API keys or network access required.

Run tests from this directory with `python3 test_app.py`. Run `python3 app.py --help` for arguments.

This is a local implementation. Review inputs and results before operational use.

For a local browser interface, run `python3 ui.py` and open http://127.0.0.1:7860. The interface binds to localhost.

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
