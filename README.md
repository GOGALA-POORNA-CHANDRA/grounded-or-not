# Grounded or Not

This project checks whether an AI answer is supported by a reference policy.

It splits the answer into sentences and checks each sentence against the policy.

## How it works

- `normalize()` cleans the text by removing extra spaces, punctuation at the end, and capital letters.
- `check_claim()` checks if a claim matches a sentence in the policy.
- `check_answer()` checks all claims in the answer and returns the results.

## Verdicts

- `supported` - The claim matches the policy.
- `not_found` - The claim was not found in the policy.

## How to run

You need Python 3 installed.

Run the checker

```bash
python3 checker.py
```

Run the tests

```bash
python3 -m unittest discover -s tests -v
```

## Test cases

I added three cases

- Supported - The answer matches the policy.
- Unsupported - The answer contains a claim missing from the policy.
- Mixed - The answer contains both supported and unsupported claims.

## Limitations

The checker uses simple text matching. It may miss claims that have the same meaning but use different words.

## What I would improve

I would improve the checker to handle paraphrased sentences and contradictions.